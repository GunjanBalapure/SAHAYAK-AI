export default function Badge({ children, className = '' }) {
  return (
    <span className={`inline-flex rounded-full bg-slate-200 px-3 py-1 text-sm font-medium text-slate-700 ${className}`}>
      {children}
    </span>
  )
}
