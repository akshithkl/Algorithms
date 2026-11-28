def generate_binary(n, output=""):
    if len(output) == n:  # Base case: when length reaches n
        print(output)
        return
    generate_binary(n, output + "0")  # Choose '0'
    generate_binary(n, output + "1")  # Choose '1'

generate_binary(3)
