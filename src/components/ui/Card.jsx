export default function Card({ children, className = '' }) {
  return (
    <div className={`rounded-3xl bg-white p-6 shadow-lg shadow-slate-200/50 ${className}`}>
      {children}
    </div>
  )
}
