from src.services.add_to_db import sp_adder, uns_adder;
from src.configs import settings
if __name__ == "__main__":
    sp_adder();
    print("Выполена операция сбора данных из новостого сайта!");

    # uns_adder();
