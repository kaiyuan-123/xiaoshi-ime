#!/usr/bin/env python3
"""
Xiaoshi IME - 拼音转英文输入法原型
Pinyin-to-English IME Prototype
"""

PINYIN_DICT = {
    "shuju": ["data", "dataset", "database"],
    "cuowu": ["error", "mistake", "bug"],
    "kaishi": ["start", "begin", "initiate"],
    "jieshu": ["end", "finish", "terminate"],
    "wenjian": ["file", "document"],
    "fuwuqi": ["server"],
    "wangluo": ["network"],
    "lianjie": ["connection", "link"],
    "yanzheng": ["authentication", "verification"],
    "shuju": ["data", "dataset", "database"],
}

def main():
    print("=" * 40)
    print("Xiaoshi IME - 拼音转英文原型")
    print("输入 'quit' 退出")
    print("=" * 40)
    
    while True:
        pinyin = input("\n拼音: ").strip().lower()
        
        if pinyin == "quit":
            print("再见!")
            break
            
        if pinyin not in PINYIN_DICT:
            print("未找到对应英文，请尝试其他拼音")
            continue
            
        candidates = PINYIN_DICT[pinyin]
        for i, word in enumerate(candidates, 1):
            print(f"  {i}. {word}")
            
        choice = input("选择 (数字): ").strip()
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(candidates):
                print(f">> 输出: {candidates[idx]}")
            else:
                print("无效选择")
        except ValueError:
            print("请输入数字")

if __name__ == "__main__":
    main()
