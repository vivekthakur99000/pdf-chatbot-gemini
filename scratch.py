from sqlalchemy import create_engine, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import Base
from app.models import Conversation, Document, Message, User

# lives in RAM, disappears when the script ends
engine = create_engine("sqlite://")
Base.metadata.create_all(engine)

with Session(engine) as db:
    # --- build the whole object graph in Python ---
    user = User(email="vivek@test.com", hashed_password="not-a-real-hash")
    doc = Document(filename="book.pdf", owner=user)
    convo = Conversation(title="First chat", document=doc)
    convo.messages.append(Message(role="user", content="What is this about?"))
    convo.messages.append(
        Message(role="assistant", content="It's about X (p. 2)", sources=[2]))

    db.add(user)        # adding the parent also saves everything attached to it
    db.commit()

    # --- read it back ---
    print("user id:", user.id)
    print("created:", user.created_at)
    # default "processing"
    print("doc status:", doc.status)
    # relationship, like populate
    print("owner email via doc:", doc.owner.email)
    print(
        "roles:", [m.role for m in user.documents[0].conversations[0].messages])
    print("sources:", convo.messages[1].sources)

    # --- query ---
    mine = db.scalars(select(Document).where(
        Document.owner_id == user.id)).all()
    print("my documents:", [d.filename for d in mine])

    # --- uniqueness is enforced by the DB ---
    db.add(User(email="vivek@test.com", hashed_password="x"))
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        print("duplicate email rejected")

    # --- cascade delete ---
    db.delete(user)
    db.commit()
    print("messages left after deleting user:",
          db.scalars(select(Message)).all())
