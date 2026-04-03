from app.db.base import Base
from app.db.session import engine

from app.db.models.trend import Trend
from app.db.models.post import Post
from app.db.models.reply import Reply
from app.db.models.run_log import RunLog


def init_db() -> None:
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_db()