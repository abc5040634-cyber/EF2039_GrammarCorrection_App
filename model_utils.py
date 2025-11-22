from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch


class GrammarCorrector:
    """
    A simple grammar correction wrapper using a pre-trained seq2seq model.
    """

    def __init__(self, model_name="prithivida/grammar_error_correcter_v1"):
        # Load tokenizer and model
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

    def correct(self, text: str) -> str:
        """
        Correct the grammar of the input English sentence.
        """
        # Tokenize input sentence
        inputs = self.tokenizer([text], return_tensors="pt", padding=True)

        # Perform inference
        with torch.no_grad():
            outputs = self.model.generate(
                **inputs, max_length=128, num_beams=4, early_stopping=True
            )

        # Decode model output
        corrected_text = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        return corrected_text
