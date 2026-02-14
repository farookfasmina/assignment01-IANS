# QUESTION-01

from collections import Counter
import matplotlib.pyplot as plt

class Cipher:
    def __init__(self):
        self.alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
class KamasutraCipher(Cipher):

    def __init__(self):
        super().__init__()
        self.key = "GJMQTVZADIORUBCEFHKLNPSWXY"

    def encrypt(self, text):
        result = ""
        for ch in text.upper():
            if ch in self.alphabet:
                index = self.alphabet.index(ch)
                result += self.key[index]
        return result
    

name = "FASMINA FAROOK"
kama = KamasutraCipher()
cipher1 = kama.encrypt(name)

print("Kamasutra Cipher:", cipher1)

class ModularCipher(Cipher):

    def encrypt(self, text):
        result = ""
        for ch in text.upper():
            if ch in self.alphabet:
                x = self.alphabet.index(ch)
                y = (7*x + 6) % 26
                result += self.alphabet[y]
        return result
    
mod = ModularCipher()
cipher2 = mod.encrypt(name)

print("Modular Cipher:", cipher2)

from collections import Counter

class FrequencyAnalyzer:

    def analyze(self, text):
        count = Counter(text)
        total = len(text)

        freq = {}
        for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            freq[ch] = (count[ch] / total) * 100

        return freq
    
    import matplotlib.pyplot as plt


    def plot(self, data, title):
        letters = list(data.keys())
        values = list(data.values())

        bars = plt.bar(letters, values)

        for bar in bars:
            y = bar.get_height()
            plt.text(bar.get_x()+0.1, y, f"{y:.1f}%")

        plt.title(title)
        plt.xlabel("Letters")
        plt.ylabel("Frequency %")
        plt.show()

fa = FrequencyAnalyzer()

freq1 = fa.analyze(cipher1)
fa.plot(freq1, "Kamasutra Cipher Frequency")

freq2 = fa.analyze(cipher2)
fa.plot(freq2, "Modular Cipher Frequency")


# QUESTION-02

class EllipticCurve:

    def __init__(self, a, b, p):
        self.a = a
        self.b = b
        self.p = p

    def point_add(self, P, Q):

        if P is None:
            return Q
        if Q is None:
            return P

        x1, y1 = P
        x2, y2 = Q

        if x1 == x2 and (y1 + y2) % self.p == 0:
            return None

        if P != Q:
            m = ((y2 - y1) * pow(x2 - x1, -1, self.p)) % self.p
        else:
            m = ((3*x1*x1 + self.a) * pow(2*y1, -1, self.p)) % self.p

        x3 = (m*m - x1 - x2) % self.p
        y3 = (m*(x1 - x3) - y1) % self.p

        return (x3, y3)

    def scalar_mult(self, k, P):
        result = None
        for _ in range(k):
            result = self.point_add(result, P)
        return result



def scalar_mult(self, k, P):
        result = None
        for _ in range(k):
            result = self.point_add(result, P)
        return result

class ECDHUser:

    def __init__(self, name, private_key, curve, G):
        self.name = name
        self.private = private_key
        self.curve = curve
        self.G = G

        self.public = curve.scalar_mult(private_key, G)
    def generate_shared_key(self, other_public):
        return self.curve.scalar_mult(self.private, other_public)


# QUESTION 02 — 

class EllipticCurve:

    def __init__(self, a, b, p):
        self.a = a
        self.b = b
        self.p = p

    def is_on_curve(self, x, y):
        left = (y * y) % self.p
        right = (x * x * x + self.a * x + self.b) % self.p
        return left == right

    def point_add(self, P, Q):

        if P is None:
            return Q
        if Q is None:
            return P

        x1, y1 = P
        x2, y2 = Q

        if x1 == x2 and (y1 + y2) % self.p == 0:
            return None
        
        if P != Q:
            m = ((y2 - y1) * pow(x2 - x1, -1, self.p)) % self.p
        else:
            
            m = ((3*x1*x1 + self.a) *
                 pow(2*y1, -1, self.p)) % self.p

        x3 = (m*m - x1 - x2) % self.p
        y3 = (m*(x1 - x3) - y1) % self.p

        return (x3, y3)

    
    def scalar_mult(self, k, P):

        result = None

        for _ in range(k):
            result = self.point_add(result, P)

        return result

curve = EllipticCurve(2, 3, 97)

G = (3, 6)

print("Is G on curve?", curve.is_on_curve(G[0], G[1]))

tim_private = 2
tim_public = curve.scalar_mult(tim_private, G)


stephen_private = 4
stephen_public = curve.scalar_mult(stephen_private, G)


shared_tim = curve.scalar_mult(tim_private, stephen_public)
shared_stephen = curve.scalar_mult(stephen_private, tim_public)


print("\n--- ECDH OUTPUT ---")
print("Tim Private Key:", tim_private)
print("Tim Public Key:", tim_public)

print("Stephen Private Key:", stephen_private)
print("Stephen Public Key:", stephen_public)

print("Shared Secret (Tim):", shared_tim)
print("Shared Secret (Stephen):", shared_stephen)

print("Keys Match:", shared_tim == shared_stephen)

  