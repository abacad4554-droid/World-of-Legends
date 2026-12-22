from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload
from .auth import verify_telegram_init_data
from .config import ALLOWED_ORIGINS
from .countries import COUNTRIES
from .database import Base, engine, get_db
from .models import Country, PlayerCountry, User
from .schemas import SelectCountryRequest

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    with Session(engine) as db:
        for code, name_en, name_fa, capital, flag in COUNTRIES:
            exists = db.scalar(select(Country).where(Country.code == code))
            if not exists:
                db.add(Country(code=code, name_en=name_en, name_fa=name_fa,
                               capital=capital, flag=flag, selectable=True))
        db.commit()
    yield

app = FastAPI(title="World of Legends API", version="0.1.0", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "X-Telegram-Init-Data"],
)

def current_user(
    x_telegram_init_data: str = Header(default="", alias="X-Telegram-Init-Data"),
    db: Session = Depends(get_db),
) -> User:
    verified = verify_telegram_init_data(x_telegram_init_data)
    data = verified["user"]
    user = db.scalar(select(User).where(User.telegram_id == verified["telegram_id"]))
    if user is None:
        user = User(
            telegram_id=verified["telegram_id"],
            username=data.get("username"),
            first_name=data.get("first_name", ""),
            last_name=data.get("last_name", ""),
        )
        db.add(user)
        db.commit()
        db.refresh(user)
    else:
        user.username = data.get("username")
        user.first_name = data.get("first_name", "")
        user.last_name = data.get("last_name", "")
        db.commit()
    return user

@app.get("/health")
def health():
    return {"ok": True, "service": "World of Legends API", "stage": 1}

@app.get("/api/countries")
def list_countries(db: Session = Depends(get_db)):
    rows = db.scalars(select(Country).options(joinedload(Country.player_country)).order_by(Country.name_en)).all()
    return [{
        "code": c.code, "name_en": c.name_en, "name_fa": c.name_fa,
        "capital": c.capital, "flag": c.flag, "selectable": c.selectable and c.player_country is None
    } for c in rows]

@app.get("/api/me")
def me(user: User = Depends(current_user), db: Session = Depends(get_db)):
    row = db.scalar(
        select(PlayerCountry).options(joinedload(PlayerCountry.country))
        .where(PlayerCountry.user_id == user.id)
    )
    return {
        "telegram_id": user.telegram_id,
        "first_name": user.first_name,
        "username": user.username,
        "country": None if row is None else {
            "code": row.country.code, "name_en": row.country.name_en,
            "name_fa": row.country.name_fa, "capital": row.country.capital,
            "flag": row.country.flag, "treasury": row.treasury,
            "oil": row.oil, "steel": row.steel, "food": row.food,
            "energy": row.energy, "technology": row.technology,
        }
    }

@app.post("/api/countries/select", status_code=201)
def select_country(
    payload: SelectCountryRequest,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    if db.scalar(select(PlayerCountry).where(PlayerCountry.user_id == user.id)):
        raise HTTPException(status_code=409, detail="You already selected a country")
    country = db.scalar(select(Country).where(Country.code == payload.country_code.upper()))
    if country is None or not country.selectable:
        raise HTTPException(status_code=404, detail="Country not found or unavailable")
    if db.scalar(select(PlayerCountry).where(PlayerCountry.country_id == country.id)):
        raise HTTPException(status_code=409, detail="This country has already been selected")
    db.add(PlayerCountry(user_id=user.id, country_id=country.id))
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Country or player was claimed by another player")
    return {"ok": True, "country_code": country.code, "message": "Country selected"}
