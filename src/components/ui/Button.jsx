export default function Button({ children, className = '', ...props }) {
  return (
    <button
      className={`rounded-md bg-blue-900 px-4 py-2 text-white transition hover:bg-blue-800 ${className}`}
      {...props}
    >
      {children}
    </button>
  )
}
