def encrypt_caesar(text, shift):
    result = ""
    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 + shift) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char
    return result


if __name__ == "__main__":
    # 1. 設定你要加密的文字與位移量
    original_text = input("請輸入文本:")
    secret_key = 5  # 這次我們換移 5 格試試看

    # 2. 進行加密
    encrypted_text = encrypt_caesar(original_text, secret_key)

    print("--- 凱薩加密並存檔工具 ---")
    print(f"原始文字: {original_text}")
    print(f"加密結果: {encrypted_text}")

    # 3. 將加密後的結果寫入文字檔 (w 代表 write 寫入模式，encoding='utf-8' 確保編碼正確)
    file_name = "secret_message.txt"
    with open(file_name, "w", encoding="utf-8") as file:
        file.write(encrypted_text)

    print(f"🎉 成功！已將加密後的密文儲存至檔案：{file_name}")