from flask import Flask, request, jsonify
from cipher.rsa import RSACipher
# from cipher.ecc import ECCCipher

app = Flask(__name__)

rsa_cipher = RSACipher()

@app.route('/api/rsa/generate_keys', methods=['GET'])
def rsa_generate_keys():
    rsa_cipher.generate_keys()
    return jsonify({'message': 'Keys generated successfully'})

@app.route("/api/rsa/encrypt", methods=["POST"])
def rsa_encrypt():
    data = request.json
    message, key_type = data['message'], data['key_type']
    private_key, public_key = rsa_cipher.load_keys()
    key = public_key if key_type == 'public' else (private_key if key_type == 'private' else None)
    if not key: return jsonify({'error': 'Invalid key type'})
    return jsonify({'encrypted_message': rsa_cipher.encrypt(message, key).hex()})

@app.route("/api/rsa/decrypt", methods=["POST"])
def rsa_decrypt():
    data = request.json
    ciphertext_hex, key_type = data['ciphertext'], data['key_type']
    private_key, public_key = rsa_cipher.load_keys()
    key = public_key if key_type == 'public' else (private_key if key_type == 'private' else None)
    if not key: return jsonify({'error': 'Invalid key type'})
    return jsonify({'decrypted_message': rsa_cipher.decrypt(bytes.fromhex(ciphertext_hex), key)})

@app.route('/api/rsa/sign', methods=['POST'])
def rsa_sign_message():
    data = request.json
    private_key, _ = rsa_cipher.load_keys()
    return jsonify({'signature': rsa_cipher.sign(data['message'], private_key).hex()})

@app.route('/api/rsa/verify', methods=['POST'])
def rsa_verify_signature():
    data = request.json
    public_key, _ = rsa_cipher.load_keys()
    is_verified = rsa_cipher.verify(data['message'], bytes.fromhex(data['signature']), public_key)
    return jsonify({'is_verified': is_verified})

# ecc_cipher = ECCCipher()

# @app.route('/api/ecc/generate_keys', methods=['GET'])
# def ecc_generate_keys():
#     ecc_cipher.generate_keys()
#     return jsonify({'message': 'Keys generated successfully'})

# @app.route('/api/ecc/sign', methods=['POST'])
# def ecc_sign_message():
#     data = request.json
#     message = data['message']
#     private_key, _ = ecc_cipher.load_keys()
#     signature = ecc_cipher.sign(message, private_key)
#     signature_hex = signature.hex()
#     return jsonify({'signature': signature_hex})

# @app.route('/api/ecc/verify', methods=['POST'])
# def ecc_verify_signature():
#     data = request.json
#     message = data['message']
#     signature_hex = data['signature']
#     public_key, _ = ecc_cipher.load_keys()
#     signature = bytes.fromhex(signature_hex)
#     is_verified = ecc_cipher.verify(message, signature, public_key)
#     return jsonify({'is_verified': is_verified})

def vigenere_cipher(text, key, decrypt=False):
    res, key = "", key.upper()
    k_idx = 0
    for c in text:
        if c.isalpha():
            shift = ord(key[k_idx % len(key)]) - 65
            if decrypt: shift = -shift
            base = 65 if c.isupper() else 97
            res += chr((ord(c) - base + shift) % 26 + base)
            k_idx += 1
        else:
            res += c
    return res

def rail_fence_cipher(text, rails, decrypt=False):
    if not decrypt:
        fence = [[] for _ in range(rails)]
        rail, step = 0, 1
        for c in text:
            fence[rail].append(c)
            if rail == 0: step = 1
            elif rail == rails - 1: step = -1
            rail += step
        return "".join("".join(r) for r in fence)
    else:
        pattern = [None] * len(text)
        rail, step = 0, 1
        for i in range(len(text)):
            pattern[i] = rail
            if rail == 0: step = 1
            elif rail == rails - 1: step = -1
            rail += step
        res = [''] * len(text)
        idx = 0
        for r in range(rails):
            for i in range(len(text)):
                if pattern[i] == r:
                    res[i] = text[idx]
                    idx += 1
        return "".join(res)

def playfair_cipher(text, key, decrypt=False):
    key_clean = "".join(dict.fromkeys((key.upper().replace("J", "I") + "ABCDEFGHIKLMNOPQRSTUVWXYZ")))
    key_chars = [c for c in key_clean if c.isalpha()]
    m = [key_chars[i:i+5] for i in range(0, 25, 5)]
    pos = {m[r][c]: (r, c) for r in range(5) for c in range(5)}
    clean = [c for c in text.upper().replace("J", "I") if c.isalpha()]
    pairs, i = [], 0
    while i < len(clean):
        a = clean[i]
        b = clean[i+1] if i+1 < len(clean) else 'X'
        if not decrypt and a == b:
            pairs.append((a, 'X'))
            i += 1
        else:
            pairs.append((a, b))
            i += 2
    res, d = "", -1 if decrypt else 1
    for a, b in pairs:
        r1, c1 = pos[a]
        r2, c2 = pos[b]
        if r1 == r2:
            res += m[r1][(c1 + d) % 5] + m[r2][(c2 + d) % 5]
        elif c1 == c2:
            res += m[(r1 + d) % 5][c1] + m[(r2 + d) % 5][c2]
        else:
            res += m[r1][c2] + m[r2][c1]
    return res

def transposition_cipher(text, cols, decrypt=False):
    if not decrypt:
        res = [''] * cols
        for i, c in enumerate(text):
            res[i % cols] += c
        return "".join(res)
    else:
        rows = (len(text) + cols - 1) // cols
        shaded = (cols * rows) - len(text)
        res = [''] * rows
        col, row = 0, 0
        for c in text:
            res[row] += c
            row += 1
            if (row == rows) or (row == rows - 1 and col >= cols - shaded):
                row = 0
                col += 1
        return "".join(res)

@app.route('/api/classic/encrypt', methods=['POST'])
def classic_encrypt():
    data = request.json
    algo, text, key = data['algorithm'], data['plain_text'], data['key']
    if algo == "Vigenere": out = vigenere_cipher(text, key, False)
    elif algo == "Rail Fence": out = rail_fence_cipher(text, int(key), False)
    elif algo == "Playfair": out = playfair_cipher(text, key, False)
    elif algo == "Transposition": out = transposition_cipher(text, int(key), False)
    else: return jsonify({'error': 'Invalid algorithm'}), 400
    return jsonify({'encrypted_message': out})

@app.route('/api/classic/decrypt', methods=['POST'])
def classic_decrypt():
    data = request.json
    algo, text, key = data['algorithm'], data['cipher_text'], data['key']
    if algo == "Vigenere": out = vigenere_cipher(text, key, True)
    elif algo == "Rail Fence": out = rail_fence_cipher(text, int(key), True)
    elif algo == "Playfair": out = playfair_cipher(text, key, True)
    elif algo == "Transposition": out = transposition_cipher(text, int(key), True)
    else: return jsonify({'error': 'Invalid algorithm'}), 400
    return jsonify({'decrypted_message': out})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
