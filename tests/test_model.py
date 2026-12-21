import unittest

import torch

from jarvis.model import JarvisGPT
from jarvis.tokenizer import ByteTokenizer


class TokenizerTests(unittest.TestCase):
    def test_ascii_round_trip(self):
        tokenizer = ByteTokenizer()
        text = "Hello Jarvis!"
        self.assertEqual(tokenizer.decode(tokenizer.encode(text)), text)


class ModelTests(unittest.TestCase):
    def test_forward_and_loss(self):
        model = JarvisGPT(
            vocab_size=256,
            context_length=16,
            embedding_dim=32,
            num_layers=2,
            num_heads=4,
            dropout=0.0,
        )
        tokens = torch.randint(0, 256, (2, 8))
        logits, loss = model(tokens, tokens)
        self.assertEqual(tuple(logits.shape), (2, 8, 256))
        self.assertIsNotNone(loss)
        self.assertTrue(torch.isfinite(loss).item())

    def test_rejects_too_long_input(self):
        model = JarvisGPT(context_length=4, embedding_dim=16, num_layers=1, num_heads=4)
        with self.assertRaises(ValueError):
            model(torch.zeros((1, 5), dtype=torch.long))


if __name__ == "__main__":
    unittest.main()
