import numpy as np


def simple_conv2d(input_matrix: np.ndarray, kernel: np.ndarray, padding: int, stride: int):
    input_height, input_width = input_matrix.shape
    kernel_height, kernel_width = kernel.shape

    # Your code here
    
    # implement a conv2d function first it adds padding

    # we already have function for padding 

    pad_matrix = np.pad(input_matrix, pad_width = ((padding, padding), (padding, padding)) , mode="constant")


    # then we iteratve with over the matrix with a stride i.e. jump 
    # and we use kernel for x_i * k_i + .... + x, k over the kernel with a jump right.

    # the we have the answer for the final outputmatrix
    new_height = ((input_height+ 2 * padding - kernel_height) // stride) + 1
    new_width = ((input_width + 2 * padding - kernel_width) // stride) + 1

    output_matrix = np.zeros((new_height, new_width))

    for i in range(new_height):
        for j in range(new_width):

            # now lets start with 
           

            start_i = i * stride
            start_j = j * stride

            window = pad_matrix[
                start_i: start_i + kernel_height,
                start_j: start_j + kernel_width
            ]


            output_matrix[i, j] = np.sum(window * kernel)

    return output_matrix
