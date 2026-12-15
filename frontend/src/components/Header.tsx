import { Layers3 } from 'lucide-react'

export default function Header() {
  return (
    <header className="bg-[#182C2A] text-white">

      <div className="mx-auto flex max-w-7xl
                      items-center justify-between
                      px-4 py-5 sm:px-6">

        <div className="flex items-center gap-3">

          <div className="rounded-xl bg-[#356B5B] p-3">
            <Layers3
              size={26}
              aria-hidden="true"
            />
          </div>

          <div>
            <p className="text-2xl font-semibold">
              PikeCPQ
            </p>

            <p className="text-sm text-green-100">
              Smart Textile Quotation System
            </p>
          </div>

        </div>

        <span className="hidden rounded-full
                         border border-white/30
                         px-4 py-2 text-sm sm:block">
          Designer workspace
        </span>

      </div>

    </header>
  )
}