from ui.main_window import MainWindow

from database.database import engine
from database.models import Base

Base.metadata.create_all(engine)

app = MainWindow()

app.mainloop()