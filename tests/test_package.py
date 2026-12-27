import unittest

import text_cli as t


class PackageTests(unittest.TestCase):
    def test_replace(self):
        self.assertEqual(t.create_replacer("а", "о")("мама"), "момо")

    def test_prefix(self):
        self.assertEqual(t.create_prefix_adder(">")("а\nб\n"), ">а\n>б")

    def test_filter(self):
        self.assertEqual(t.create_word_filter(3)("я и кот\nон"), "кот\n")

    def test_pipeline(self):
        pipe = t.create_pipeline([str.strip, str.upper])
        self.assertEqual(pipe(" кот "), "КОТ")

    def test_log(self):
        with self.assertLogs(level="INFO") as log:
            self.assertEqual(t.log_calls(len)("кот"), 3)
        self.assertEqual(len(log.output), 2)

    def test_count(self):
        size = t.count_calls(len)
        size("раз")
        size("два")
        self.assertEqual(size.call_count, 2)

    def test_retry(self):
        values = iter(["нет", "5"])

        @t.retry(2)
        def number():
            return int(next(values))

        self.assertEqual(number(), 5)

    def test_retry_error(self):
        with self.assertRaises(ValueError):
            t.retry(2)(int)("нет")

    def test_analyzer(self):
        data = t.TextAnalyzer(" кот ")
        self.assertEqual(data(str.strip), "кот")
        self.assertEqual(len(data), 3)
        data.history().clear()
        self.assertEqual(data.history(), ["strip"])
        self.assertEqual(str(data), "TextAnalyzer(len=3, preview='кот')")

    def test_processor(self):
        steps = [str.lower, t.create_replacer("кот", "кит")]
        processor = t.TextProcessor(steps)
        self.assertEqual(len(processor), 2)
        self.assertEqual(list(processor), steps)
        self.assertEqual(processor.process("КОТ"), "кит")
