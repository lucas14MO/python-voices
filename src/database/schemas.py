"Schemas del ORM (SQLAlchemy)."
from sqlalchemy import BigInteger, Boolean, Integer, MetaData, String, false, true
from sqlalchemy.orm import declarative_base, Mapped, mapped_column

# sqlite solo autoincrementa con "INTEGER PRIMARY KEY"
BigIntPK = BigInteger().with_variant(Integer, "sqlite")

Base = declarative_base()

class Message(Base):
    __tablename__ = "messages"

    id: Mapped[int] = mapped_column(BigIntPK, primary_key=True, autoincrement=True)
    
    name: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    desc: Mapped[str] = mapped_column(String(250), unique=True, index=True)
