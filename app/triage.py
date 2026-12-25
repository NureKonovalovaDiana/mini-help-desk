import json
import re
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

Category = Literal["frontend", "backend", "account", "other"]
Priority = Literal["low", "medium", "high"]

CARDS_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "category_cards.json"
)


class Suggestion(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        strict=True,
        str_strip_whitespace=True,
    )

    category: Category
    priority: Priority
    summary: str = Field(min_length=1, max_length=160)


def load_cards():
    return json.loads(CARDS_PATH.read_text(encoding="utf-8"))


def contains_any(text, keywords):
    return any(keyword in text for keyword in keywords)


def retrieve_cards(title, description):
    text = f"{title} {description}".lower()
    words = re.findall(r"\w+", text)
    scored = []

    for card in load_cards():
        score = sum(
            any(word.startswith(keyword) for word in words)
            if " " not in keyword
            else keyword in text
            for keyword in card["keywords"]
        )
        if score > 0:
            scored.append((score, card))

    scored.sort(key=lambda item: -item[0])

    if not scored:
        return [
            card for card in load_cards()
            if card["id"] == "C-OTHER"
        ]

    return [card for _, card in scored[:2]]


class RuleBasedClassifier:
    def classify(self, title: str, description: str) -> Suggestion:
        text = f"{title} {description}".lower()

        return Suggestion(
            category=self.classify_category(text),
            priority=self.classify_priority(text),
            summary=self.make_summary(title, description),
        )

    def classify_category(self, text: str) -> Category:
        if contains_any(text, (
            "парол", "вхід", "вход", "ввій",
            "сесі", "обліков", "дозвол",
            "приватн", "авторизац",
            "прав доступу", "розмежуван",
        )):
            return "account"

        if contains_any(text, (
            "інструкц", "документац", "faq",
            "просимо додати", "хотілося б",
            "нову можливість",
        )):
            return "other"

        if contains_any(text, (
            "api", "sql", "сервер", "баз",
            "збереж", "http", "csv",
        )):
            return "backend"

        if contains_any(text, (
            "кноп", "ікон", "екран", "рамк",
            "макет", "форм", "клавіш",
            "інтерфейс", "верст", "телефон",
        )):
            return "frontend"

        return "other"

    def classify_priority(self, text: str) -> Priority:
        if contains_any(text, (
            "втрату даних", "втрата даних",
            "чужі приватні", "порушення розмежування",
            "порушення прав доступу",
        )):
            return "high"

        if (
            contains_any(text, (
                "всіх користувачів",
                "усіх користувачів",
                "всім користувачам",
                "усі користувачі",
            ))
            and contains_any(text, (
                "обхідного шляху немає",
                "без обхідного",
                "альтернативи немає",
            ))
        ):
            return "high"

        if contains_any(text, (
            "усі дії працюють",
            "всі функції працюють",
            "всі інші функції працюють",
            "поточних збоїв немає",
            "несправностей немає",
            "робота не порушена",
            "робота не порушені",
            "збоїв або блокування немає",
            "косметич",
            "один піксель",
        )):
            return "low"

        return "medium"

    def make_summary(self, title: str, description: str) -> str:
        text = " ".join((description.strip() or title).split())
        if not text:
            return "Недостатньо відомостей про звернення."

        if len(text) <= 160:
            return text

        return text[:157].rsplit(" ", 1)[0] + "..."
