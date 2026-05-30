def decrypt_caesar(text, shift):
    result = ""
    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 - shift) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) - 97 - shift) % 26 + 97)
        else:
            result += char
    return result


if __name__ == "__main__":
    secret_key = 5  # 位移量必須跟加密時的一模一樣才能正確解密
    file_name = "secret_message.txt"

    print("--- 凱薩讀檔並解密工具 ---")

    # 1. 使用 try-except 預防檔案不存在的錯誤
    try:
        # 2. 讀取文字檔 (r 代表 read 讀取模式)
        with open(file_name, "r", encoding="utf-8") as file:
            cipher_text = file.read()

        print(f"成功讀取檔案！密文字串為: {cipher_text}")

        # 3. 進行解密
        decrypted_text = decrypt_caesar(cipher_text, secret_key)
        print(f"解密還原結果: {decrypted_text}")

    except FileNotFoundError:
        print(f"❌ 錯誤：找不到檔案 '{file_name}'。請先執行 encrypt.py 產生檔案！")