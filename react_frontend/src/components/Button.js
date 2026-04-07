export default function Button({ children, ...props }) {
  return <button className="rounded-xl bg-indigo-600 px-4 py-2 text-sm font-medium" {...props}>{children}</button>;
}
