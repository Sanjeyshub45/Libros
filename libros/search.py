import frappe
from frappe.search.sqlite_search import SQLiteSearch


class LibrosSearch(SQLiteSearch):

    INDEX_NAME = "libros_search.db"

    INDEX_SCHEMA = {
        "metadata_fields": [
            "isbn",
            "author_name",
            "category_name",
            "publisher_name",
            "status"
        ],
        "tokenizer": "unicode61 remove_diacritics 2 tokenchars '-_'"
    }

    INDEXABLE_DOCTYPES = {
        "Book": {
            "fields": [
                "name",
                {"title": "book_title"},
                {"content": "book_title"},
                "isbn",
                "author_name",
                "category_name",
                "publisher_name",
                "status",
                "modified"
            ]
        }
    }

    def prepare_document(self, doc):
        document = super().prepare_document(doc)

        if not document:
            return None

        content_parts = [
            doc.book_title or "",
            doc.isbn or "",
            doc.author_name or "",
            doc.category_name or "",
            doc.publisher_name or "",
            doc.status or ""
        ]

        document["content"] = " ".join(
            filter(None, content_parts)
        )

        return document

    def get_search_filters(self):
        """Return permission filters for current user."""

        return {}