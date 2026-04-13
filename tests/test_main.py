import unittest

from animal_tree import animal_classification_tree, four_leg_question
from main import build_page_tree


class BuildPageTreeTests(unittest.TestCase):
    def test_build_page_tree_from_root(self):
        root_spec = build_page_tree(animal_classification_tree)

        self.assertEqual(root_spec.title_prefix, "1")
        self.assertEqual(len(root_spec.children), 3)

        mammal_spec = root_spec.children[0]
        self.assertEqual(mammal_spec.option_label, "Mammal")
        self.assertEqual(mammal_spec.node.question_text, "How many legs?")
        self.assertEqual(len(mammal_spec.children), 2)
        self.assertEqual(mammal_spec.children[0].option_label, "Two legs")
        self.assertEqual(mammal_spec.children[1].option_label, "Four legs")

    def test_build_page_tree_from_subquestion(self):
        subtree_spec = build_page_tree(four_leg_question)

        self.assertEqual(subtree_spec.title_prefix, "1")
        self.assertEqual(subtree_spec.node.question_text, "Large or small?")
        self.assertEqual(len(subtree_spec.children), 2)
        self.assertEqual(subtree_spec.children[0].option_label, "Small")
        self.assertEqual(subtree_spec.children[1].option_label, "Large")
