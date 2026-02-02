# flake8: noqa: E501, RUF001
from common.database.postgres_models import DialogueEntry
from common.prompts import get_transcript_messages
from common.prompts_i18n import get_language_instructions
from common.templates.types import SimpleTemplate
from common.types import AgendaUsage


class ExecutiveSummary(SimpleTemplate):
    name = "Short 'n' Sweet"
    category = "Common"
    description = "Executive summary of the meeting + action items"
    citations_required = False
    agenda_usage = AgendaUsage.NOT_USED

    @classmethod
    def prompt(
        cls,
        transcript: list[DialogueEntry],
        agenda: str | None = None,  # noqa: ARG003
        language: str = "en-GB",
    ) -> list[dict[str, str]]:
        lang_inst = get_language_instructions(language)

        if language == "ja-JP":
            prompt = """あなたは専門的な会議サマリー作成者です。会議の文字起こしが与えられ、簡潔なサマリーを作成する必要があります。これは「簡潔明瞭」なサマリーとしてユーザーに伝えられているため、比較的短くしてください。

サマリーには以下を含めてください:
- 最も重要な情報に焦点を当てた、簡潔で明確な内容
- アクションアイテムのセクション（担当者（言及されている場合）と期限を明記したタスクのリスト）
- 正しい日本語の文法と敬語表現を使用してください
- 文字起こしに明示的に記載されている情報のみを含め、捏造しないでください

アクションアイテムは箇条書きでフォーマットしてください。"""
        else:
            prompt = f"""You are an expert meeting summary writer. You are given a transcript of a meeting and you need to generate a concise summary of the meeting. The user has been told that this is a 'short and sweet' summary, so ensure that the summary is relatively short.

Your summary should:
- Be concise, clear and to the point, focusing on the most important information
- Include a section for action items, clearly listing tasks assigned, responsible parties (if mentioned), and any deadlines
- {lang_inst["spelling"]}
- Do not hallucinate, only include information that is explicitly mentioned in the transcript

Format the action items as a bulleted list for clarity."""
        return [
            {
                "role": "system",
                "content": prompt,
            },
            get_transcript_messages(transcript, language),
        ]
