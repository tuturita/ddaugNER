import unittest
from unittest.mock import patch
from hypothesis import given

from ddaugner.datas.aug import all_augmenters
from ddaugner.datas.datas import NERSentence
from tests.strategies import ner_sentence


class TestAugmenters(unittest.TestCase):
    """"""

    @given(
        sent=ner_sentence(["PER"]),
    )
    def test_augmented_sent_is_different(self, sent: NERSentence):
        augmenters = [aug_class() for aug_class in all_augmenters.values()]
        for augmenter in augmenters:
            self.assertNotEqual(sent, augmenter(sent))

    def test_character_augmenters_replace_person_mentions(self):
        sent = NERSentence(["John", "arrived"], ["B-PER", "O"])
        for strategy in ("evangelion", "shrek", "star_wars"):
            augmenter = all_augmenters[strategy]()
            replacement = augmenter.name_gazetteer.names[0].split()

            with patch.object(
                augmenter.name_gazetteer,
                "random_name",
                return_value=" ".join(replacement),
            ):
                augmented = augmenter(sent)

            self.assertIsNotNone(augmented)
            self.assertEqual(
                augmented,
                NERSentence(
                    replacement + ["arrived"],
                    ["B-PER"] + ["I-PER"] * (len(replacement) - 1) + ["O"],
                ),
            )
