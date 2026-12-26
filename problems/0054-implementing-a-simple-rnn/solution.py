import numpy as np

def rnn_forward(input_sequence: list[list[float]], initial_hidden_state: list[float], Wx: list[list[float]], Wh: list[list[float]], b: list[float]) -> list[float]:
    # Your code here

    h_prev = np.array(initial_hidden_state)

    Wx = np.array(Wx)
    Wh = np.array(Wh)
    b = np.array(b)

    n = len(input_sequence[0])

    h_prev = initial_hidden_state
    for i, word in enumerate(input_sequence):
        word = np.array(word)
        h_cur = np.tanh(Wx @ word + Wh @  h_prev + b)
        h_prev = h_cur

    final_hidden_state = h_prev

    return final_hidden_state