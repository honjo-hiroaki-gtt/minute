"""Internationalization support for prompts and templates."""

LANGUAGE_INSTRUCTIONS: dict[str, dict[str, str]] = {
    "en-GB": {
        "spelling": "Use British English spelling and conventions",
        "terminology": "Ensure proper use of UK government-specific terminology (e.g., 'COBR' not 'Cobra')",
        "transcript_header": "Here is the meeting transcript:",
        "timezone": "Europe/London",
        "meeting_overview": "Meeting Overview",
        "attendees": "Attendees",
        "executive_summary": "Executive Summary",
        "discussion_points": "Discussion Points",
        "key_decisions": "Key Decisions",
        "action_items": "Action Items",
        "next_steps": "Next Steps",
    },
    "ja-JP": {
        "spelling": "日本語の正しい文法と敬語表現を使用してください",
        "terminology": "ビジネス用語と適切な敬称を使用してください",
        "transcript_header": "以下が会議の文字起こしです:",
        "timezone": "Asia/Tokyo",
        "meeting_overview": "会議概要",
        "attendees": "出席者",
        "executive_summary": "エグゼクティブサマリー",
        "discussion_points": "議論内容",
        "key_decisions": "決定事項",
        "action_items": "アクションアイテム",
        "next_steps": "次のステップ",
    },
}


def get_language_instructions(language: str) -> dict[str, str]:
    """Get language-specific instructions for the given language code.

    Args:
        language: Language code (e.g., "en-GB", "ja-JP")

    Returns:
        Dictionary containing language-specific instructions
    """
    return LANGUAGE_INSTRUCTIONS.get(language, LANGUAGE_INSTRUCTIONS["en-GB"])
