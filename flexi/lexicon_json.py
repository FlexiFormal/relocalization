from typing import Self
from pathlib import Path
from pydantic import BaseModel, ConfigDict

__all__ = [
    'LexiconJson',
    'MetaJson',
    'WordJson',
    'VerbalizationJson',
    'SymbolJson',
    'read_lexicon_json',
    'write_lexicon_json'
]


# JSON Format of Verbalization Lexica

class LexiconJson(BaseModel):
    """A verbalization lexicon in the JSON format."""

    model_config = ConfigDict(strict=True)

    @classmethod
    def deserialize(cls, json_string: str) -> Self:
        """Deserialize a JSON string to a `LexiconJson` object."""
        return cls.model_validate_json(json_string)

    def serialize(self) -> str:
        """Serialize a `LexiconJson` object as a JSON string."""
        return self.model_dump_json(indent=2,exclude_none=True)

    meta: MetaJson
    words: list[WordJson] | None = None
    verbalizations: list[VerbalizationJson] | None = None
    symbols: list[SymbolJson] | None = None

class MetaJson(BaseModel):
    """The `meta` entry of a verbalization lexicon in the JSON format."""

    model_config = ConfigDict(strict=True)

    name: str
    date: str | None = None
    version: str | None = None
    source: str | None = None
    language: str | None = None
    dependencies: list[str] | None = None
    grammar: str | None = None

class WordJson(BaseModel):
    """An element of the `words` list of a verbalization lexicon in the JSON format."""

    model_config = ConfigDict(strict=True)

    gf_id: str
    gf_definition: str
    language: str | None = None

class VerbalizationJson(BaseModel):
    """An element of the `verbalizations` list of a verbalization lexicon in the JSON format."""

    model_config = ConfigDict(strict=True)

    id: str
    verbalization_pattern: str
    gf_type: str
    subject: int

class SymbolJson(BaseModel):
    """An element of the `symbols` list of a verbalization lexicon in the JSON format."""

    model_config = ConfigDict(strict=True)

    id: str
    verbalizations: list[SymbolVerbalizationJson]

class SymbolVerbalizationJson(BaseModel):
    """An element of the `symbols/verbalizations` list of a verbalization lexicon in the JSON format."""

    model_config = ConfigDict(strict=True)

    id: str
    signature: str | None = None
    language: str | None = None


# Import and Export
    
def read_lexicon_json(path: str) -> LexiconJson:
    """
    Read and validate a verbalization lexicon from a JSON file.

    Args:
        path: Path to the JSON file.

    Returns:
        A `LexiconJson` objects that corresponds to the entries of the JSON file.

    Raises:
        pydantic.ValidationError: If the JSON is invalid or does not match `LexiconJson`.
    """
    return LexiconJson.deserialize(Path(path).read_bytes())

def write_lexicon_json(path: str, lexicon_json: LexiconJson) -> None:
    """
    Export a `LexiconJson` object as a JSON file.

    Args:
        path: Path of the JSON file.
        lexicon_json: The `LexiconJson` objects to be exported. 
    """
    Path(path).write_text(lexicon_json.serialize, encoding="utf-8")


# Test

def _test() -> None:
    lexicon_json_1: LexiconJson = LexiconJson.model_validate({
        'meta': {
            'name': 'cantor',
            'date': '2026-11-27',
            'version': '2.0.1',
            'source': '$NAPROCHE_HOME/math/examples/cantor.ftl',
            'language': 'eng',
            'dependencies': ['naproche_core'],
            'grammar': 'Forthel'
        },
        'words': [
            {
                'gf_id': 'surjection:N',
                'gf_definition': 'mkN "surjection"',
                'language': 'eng'
            },
            {
                'gf_id': 'powerset:N',
                'gf_definition': 'mkN "powerset"',
                'language': 'eng'
            }
        ],
        'verbalizations': [
            {
                'id': 'surjection_from_to',
                'verbalization_pattern': 'surjection:N from ?2 to ?3',
                'gf_type': 'N',
                'subject': 1
            },
            {
                'id': 'powerset_of',
                'verbalization_pattern': 'powerset:N of ?2',
                'gf_type': 'DefN',
                'subject': 1
            }
        ],
        'symbols': [
            {
                'id': 'aSurjectionFromTo',
                'verbalization': [
                    {
                        'id': 'surjection_from_to',
                        'signature': 'ddd',
                        'language': 'eng'
                    }
                ]
            },
            {
                'id': 'thePowersetOf',
                'verbalization': [
                    {
                        'id': 'powerset_of',
                        'signature': 'dd',
                        'language': 'eng'
                    }
                ]
            }
        ]
    })

    json_string = lexicon_json_1.serialize()
    lexicon_json_2 = LexiconJson.deserialize(json_string)

    if lexicon_json_1 == lexicon_json_2:
        print('Test successful')
    else:
        print('Test failed')

