from cipher_solver.simple import SimpleSolver

with open('encrypted.txt','r') as f:
    text = f.read()

# Solve a cipher.
s = SimpleSolver(text)
s.solve()
print(s.plaintext())  # "I am already far north of London."
print(s.decryption_key())  # "goaskbihxvrldepfwntmzqjucy"

s.reset()  # Discard current solution to start over.
s.solve()
print(s.plaintext())  # We have an alternative solution now.
print(s.decryption_key())  # "goaskbihxvrldepfwntmzqjucy"

s.reset()  # Discard current solution to start over.
s.solve()
print(s.plaintext())  # We have an alternative solution now.
print(s.decryption_key())  # "goaskbihxvrldepfwntmzqjucy"

s.reset()  # Discard current solution to start over.
s.solve()
print(s.plaintext())  # We have an alternative solution now.
print(s.decryption_key())  # "goaskbihxvrldepfwntmzqjucy"

# Solve using the original key swap method instead.
# d = SimpleSolver("U kn kgmhksz tkm exmpb xt Gxesxe.", method="deterministic")
# d.solve()
# print(s.plaintext())