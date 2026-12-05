import os
import time
import webbrowser
from pathlib import Path

import pandas
import pyautogui


LOGIN_URL = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
LOGIN_FIELD_POSITION = (807, 365)
PAGE_LOAD_SECONDS = 6
LOGIN_LOAD_SECONDS = 4


def load_products(csv_path: Path) -> pandas.DataFrame:
    if not csv_path.is_file():
        raise FileNotFoundError(
            f"Arquivo CSV não encontrado: {csv_path}. "
            "Defina PRODUTOS_CSV ou coloque produtos.csv ao lado deste script."
        )

    products = pandas.read_csv(csv_path, encoding="utf-8-sig")
    if products.empty:
        raise ValueError(f"O arquivo CSV não contém produtos: {csv_path}")

    return products


def get_credentials() -> tuple[str, str]:
    email = os.getenv("AUTOMACAO_EMAIL")
    password = os.getenv("AUTOMACAO_SENHA")

    if not email or not password:
        raise ValueError(
            "Defina as variáveis de ambiente AUTOMACAO_EMAIL e AUTOMACAO_SENHA "
            "antes de executar o programa."
        )

    return email, password


def login(email: str, password: str) -> None:
    pyautogui.FAILSAFE = True
    pyautogui.PAUSE = 1

    webbrowser.open(LOGIN_URL)
    time.sleep(PAGE_LOAD_SECONDS)

    pyautogui.click(*LOGIN_FIELD_POSITION)
    pyautogui.write(email)
    pyautogui.press("tab")
    pyautogui.write(password)
    pyautogui.press("tab")
    pyautogui.press("enter")

    time.sleep(LOGIN_LOAD_SECONDS)


def main() -> None:
    script_dir = Path(__file__).resolve().parent
    csv_path = Path(
        os.getenv("PRODUTOS_CSV", str(script_dir / "produtos.csv"))
    )
    products = load_products(csv_path)
    email, password = get_credentials()

    print(
        f"Planilha carregada: {len(products)} produtos. "
        f"Colunas: {', '.join(map(str, products.columns))}"
    )
    login(email, password)
    print(
        "Login enviado. O preenchimento e o cadastro dos produtos "
        "ainda precisam ser implementados."
    )


if __name__ == "__main__":
    main()
