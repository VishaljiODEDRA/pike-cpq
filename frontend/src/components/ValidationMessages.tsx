import type {
  ValidationIssue
} from '../types/quote'

export default function ValidationMessages({
  issues,
}: {
  issues: ValidationIssue[]
}) {

  if (!issues.length) return null

  return (
    <div className="space-y-2" aria-live="polite">

      {issues.map((issue, index) => (
        <div
          key={`${issue.rule_id}-${index}`}
          className={
            issue.severity === 'error'
              ? 'rounded-lg bg-red-50 p-3 text-red-800'
              : 'rounded-lg bg-amber-50 p-3 text-amber-900'
          }
        >
          <strong>
            {issue.severity === 'error'
              ? 'Error: '
              : 'Review required: '}
          </strong>

          {issue.message}
        </div>
      ))}

    </div>
  )
}