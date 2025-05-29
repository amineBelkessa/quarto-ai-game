import pickle

def save_game_state(game):
    with open("game_state.pkl", "wb") as f:
        pickle.dump(game, f)

def load_game_state():
    try:
        with open("game_state.pkl", "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return None
