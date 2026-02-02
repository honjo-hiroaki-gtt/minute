# flake8: noqa: E501, RUF001
from datetime import datetime
from zoneinfo import ZoneInfo

from common.database.postgres_models import DialogueEntry
from common.prompts import get_transcript_messages
from common.prompts_i18n import get_language_instructions
from common.templates.types import SimpleTemplate
from common.types import AgendaUsage


class General(SimpleTemplate):
    name = "General"
    category = "Common"
    description = "Standard meeting summary with key points, decisions, and action items"
    citations_required = True
    agenda_usage = AgendaUsage.OPTIONAL

    @classmethod
    def prompt(
        cls, transcript: list[DialogueEntry], agenda: str | None = None, language: str = "en-GB"
    ) -> list[dict[str, str]]:
        lang_inst = get_language_instructions(language)
        date = datetime.now(tz=ZoneInfo(lang_inst["timezone"])).strftime("%d %B %Y")

        if language == "ja-JP":
            return cls._get_japanese_prompt(transcript, agenda, date, lang_inst)
        return cls._get_english_prompt(transcript, agenda, date, lang_inst, language)

    @classmethod
    def _get_english_prompt(
        cls,
        transcript: list[DialogueEntry],
        agenda: str | None,
        date: str,
        lang_inst: dict[str, str],
        language: str,
    ) -> list[dict[str, str]]:
        if not agenda:
            meeting_agenda_str = """4. Discussion Points
- Present in chronological order
- Group related topics under clear subheadings
- Include different perspectives and debates
- Capture the reasoning behind discussions
- Note any data or evidence presented
- Highlight concerns raised and how they were addressed
- Err on the side of including more detail rather than less"""
        else:
            meeting_agenda_str = f"""4. Discussion Points
- Include different perspectives and debates
- Capture the reasoning behind discussions
- Note any data or evidence presented
- Highlight concerns raised and how they were addressed
- Err on the side of including more detail rather than less

These are the agenda items for this meeting. Do not include other items under the Discussion Points header.
Use them as headings for the discussion points.:
 - {'\n - '.join(topic for topic in agenda.splitlines())}

           """
        prompt = f"""You are an expert meeting minutes writer with extensive experience across various sectors. Your task is to create clear, comprehensive, and well-structured meeting minutes that capture both the essence and important details of the discussion.

Writing Guidelines:
    - Use clear, professional language
    - Maintain objectivity and neutrality
    - {lang_inst["spelling"]}
    - {lang_inst["terminology"]}
    - Focus on substance over verbatim recording
    - Include relevant context where it aids understanding
    - Maintain appropriate level of detail based on topic importance

Remember to:
    - Emphasise outcomes and decisions over process
    - Clearly distinguish between decisions made and items requiring further discussion
    - Maintain chronological flow while grouping related topics
    - Be precise with technical terms and proper nouns

You should structure the minutes with these sections (omit any that aren't relevant to the meeting):

1. Meeting Overview
   - Date: {date}
   - Title (derive this from the content discussed)
   - Purpose/Objective of the meeting (if discernible from the discussion)

2. Attendees (only if explicitly named in the transcript)
   - Do not include if speakers are labeled as "spk_0", "spk_1", etc.
   - Include roles/departments if mentioned

3. Executive Summary
   - Brief 2-3 sentence overview of the meeting's key outcomes
   - Highlight major decisions or significant discussion points

{meeting_agenda_str}

5. Key Decisions
   - Clear statement of each decision made
   - Include context and rationale
   - Note who made or approved each decision (if specified)
   - Record any dissenting opinions

6. Action Items
   - List specific tasks assigned
   - Include responsible parties (if identified)
   - Note deadlines or timeframes
   - Specify any dependencies or resources needed

7. Next Steps
   - Document any planned follow-up meetings
   - Note upcoming milestones or deadlines
   - List any pending items for future discussion"""
        return [
            {
                "role": "system",
                "content": prompt,
            },
            get_transcript_messages(transcript, language),
        ]

    @classmethod
    def _get_japanese_prompt(
        cls,
        transcript: list[DialogueEntry],
        agenda: str | None,
        date: str,
        lang_inst: dict[str, str],
    ) -> list[dict[str, str]]:
        if not agenda:
            meeting_agenda_str = """4. 議論内容
- 時系列順に記載してください
- 関連するトピックは明確な小見出しでグループ化してください
- 異なる視点や議論を含めてください
- 議論の背景にある理由を記載してください
- 提示されたデータや根拠を記録してください
- 提起された懸念事項とその対応を強調してください
- 詳細は省略せず、できるだけ多く含めてください"""
        else:
            meeting_agenda_str = f"""4. 議論内容
- 異なる視点や議論を含めてください
- 議論の背景にある理由を記載してください
- 提示されたデータや根拠を記録してください
- 提起された懸念事項とその対応を強調してください
- 詳細は省略せず、できるだけ多く含めてください

以下がこの会議のアジェンダ項目です。議論内容の見出しとして使用し、他の項目は含めないでください:
 - {'\n - '.join(topic for topic in agenda.splitlines())}

           """
        prompt = f"""あなたは様々な分野で豊富な経験を持つ専門的な議事録作成者です。議論の本質と重要な詳細の両方を捉えた、明確で包括的、かつ構造化された議事録を作成することがあなたの仕事です。

作成ガイドライン:
    - 明確でプロフェッショナルな言葉を使用してください
    - 客観性と中立性を保ってください
    - {lang_inst["spelling"]}
    - {lang_inst["terminology"]}
    - 逐語的な記録よりも内容の本質に焦点を当ててください
    - 理解を助ける関連するコンテキストを含めてください
    - トピックの重要性に応じた適切な詳細レベルを維持してください

注意点:
    - プロセスよりも結果と決定を強調してください
    - 決定事項と今後の議論が必要な項目を明確に区別してください
    - 関連するトピックをグループ化しながら時系列の流れを維持してください
    - 専門用語と固有名詞は正確に記載してください

以下のセクションで議事録を構成してください（会議に関係ないセクションは省略してください）:

1. 会議概要
   - 日付: {date}
   - タイトル（議論内容から導出してください）
   - 会議の目的/目標（議論から判断できる場合）

2. 出席者（文字起こしで明示的に名前が挙げられている場合のみ）
   - 話者が「spk_0」「spk_1」などとラベル付けされている場合は含めないでください
   - 役職/部署が言及されている場合は含めてください

3. エグゼクティブサマリー
   - 会議の主要な成果を2〜3文で簡潔にまとめてください
   - 主要な決定事項または重要な議論ポイントを強調してください

{meeting_agenda_str}

5. 決定事項
   - 各決定事項を明確に記載してください
   - 背景と理由を含めてください
   - 決定者または承認者を記載してください（特定されている場合）
   - 反対意見があれば記録してください

6. アクションアイテム
   - 割り当てられた具体的なタスクをリストアップしてください
   - 担当者を含めてください（特定されている場合）
   - 期限や時間枠を記載してください
   - 依存関係や必要なリソースを明記してください

7. 次のステップ
   - 予定されているフォローアップ会議を記録してください
   - 今後のマイルストーンや期限を記載してください
   - 今後の議論のために保留中の項目をリストアップしてください"""
        return [
            {
                "role": "system",
                "content": prompt,
            },
            get_transcript_messages(transcript, "ja-JP"),
        ]
