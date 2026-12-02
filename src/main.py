if __package__:
    from .game import Game
else:
    # Поддержка запуска командой python src/main.py.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from src.game import Game


def main():
    # Создаём окно и запускаем цикл обработки событий.
    game = Game()
    game.init()
    game.run()


if __name__ == "__main__":
    main()
