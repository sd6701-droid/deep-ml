import numpy as np

def compute_qkv(X, W_q, W_k, W_v):
    """Compute Query, Key, Value matrices from input X and weight matrices."""
    Q = np.dot(X, W_q)
    K = np.dot(X, W_k)
    V = np.dot(X, W_v)
    return Q, K, V

def self_attention(Q, K, V):
    """
    Compute scaled dot-product self-attention.
    
    Args:
        Q: Query matrix of shape (seq_len, d_k)
        K: Key matrix of shape (seq_len, d_k)
        V: Value matrix of shape (seq_len, d_v)
    
    Returns:
        Attention output of shape (seq_len, d_v)
    """
    # Your code here

    # we have Q, k, V 
    N, dim_len = Q.shape
    attn_wts = (Q @ K.T) / np.sqrt(dim_len)

    out_wts = [i - np.max(i) for i in attn_wts]
    out_wts = [ np.exp(i) / (np.sum(np.exp(i))) for i in attn_wts]

    # now 
    #out_wts = np.transpose(out_wts, axes = (-1, -2))
    output = out_wts @ V
    
    return output
