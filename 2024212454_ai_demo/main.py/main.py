"""
中文文本摘要 Demo — 基于 Hugging Face transformers（Pegasus 中文摘要）
运行前安装: pip install torch transformers sentencepiece
"""

from transformers import AutoTokenizer, AutoModelForSeq2SeqLM


def summarize(text: str, max_input_len: int = 512, max_summary_len: int = 128) -> str:
    """对中文长文本生成摘要。"""
    # 中文 Pegasus 摘要模型（首次运行会自动从 Hugging Face 下载）
    model_name = "IDEA-CCNL/Randeng-Pegasus-238M-Summary-Chinese"

    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

    # 编码输入，截断过长文本
    inputs = tokenizer(
        text,
        max_length=max_input_len,
        truncation=True,
        return_tensors="pt",
    )

    # 生成摘要 token
    output_ids = model.generate(
        **inputs,
        max_length=max_summary_len,
        min_length=8,
        num_beams=4,
        length_penalty=1.0,
        early_stopping=True,
    )

    summary = tokenizer.decode(output_ids[0], skip_special_tokens=True)
    return summary.strip()


def main() -> None:
    # 示例中文原文（可替换为 input() 或读文件）
    sample_text = """
    人工智能是计算机科学的一个分支，它企图了解智能的实质，并生产出一种新的能以人类智能
    相似的方式做出反应的智能机器。该领域的研究包括机器人、语言识别、图像识别、自然语言
    处理和专家系统等。近年来，深度学习推动了人工智能在语音识别、机器翻译、自动驾驶等
    领域的广泛应用。各国政府与企业纷纷加大投入，希望在新一轮科技竞争中占据优势。
    与此同时，人们也关注算法偏见、数据隐私与就业结构变化等伦理与社会问题。
    """

    print("=" * 50)
    print("【原文】")
    print(sample_text.strip())
    print("=" * 50)
    print("正在生成摘要（首次运行需下载模型，请耐心等待）...\n")

    result = summarize(sample_text)
    print("【摘要】")
    print(result)
    print("=" * 50)


if __name__ == "__main__":
    main()
