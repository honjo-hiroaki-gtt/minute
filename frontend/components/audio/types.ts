import { SupportedLanguageCode } from '@/components/language-select/language-select'
import { Template } from '@/types/templates'

export type TranscriptionForm = {
  file: Blob | File | null
  template: Template
  agenda?: string
  recordingId?: string
  language: SupportedLanguageCode
}
