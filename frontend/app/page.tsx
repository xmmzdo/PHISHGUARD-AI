export default function Home() {
  return (
    <main className="min-h-screen bg-[#080d18] text-white">
      <nav className="flex items-center justify-between border-b border-slate-800 px-8 py-5">
        <h1 className="text-2xl font-bold tracking-wide">
          PHISHGUARD<span className="text-cyan-400"> AI</span>
        </h1>

        <div className="flex items-center gap-6 text-sm text-slate-300">
          <a href="#" className="hover:text-cyan-400">Home</a>
          <a href="#" className="hover:text-cyan-400">Documentation</a>
          <button className="rounded-lg bg-cyan-500 px-5 py-2 font-semibold text-slate-950 hover:bg-cyan-400">
            Get Started
          </button>
        </div>
      </nav>

      <section className="mx-auto max-w-5xl px-6 py-24 text-center">
        <div className="mb-6 inline-block rounded-full border border-cyan-500/30 bg-cyan-500/10 px-4 py-2 text-sm text-cyan-300">
          AI-Powered Cybersecurity Platform
        </div>

        <h2 className="text-5xl font-bold leading-tight md:text-7xl">
          Detect Phishing.
          <br />
          <span className="text-cyan-400">Protect Your Inbox.</span>
        </h2>

        <p className="mx-auto mt-7 max-w-2xl text-lg leading-8 text-slate-400">
          Analyse suspicious emails, identify malicious URLs, and detect
          phishing threats using machine learning and threat intelligence.
        </p>

        <div className="mx-auto mt-12 max-w-3xl rounded-2xl border border-slate-700 bg-[#111a2b] p-6 text-left shadow-2xl">
          <label className="mb-3 block text-sm font-semibold text-slate-300">
            Email Content Analysis
          </label>

          <textarea
            placeholder="Paste your suspicious email content here..."
            className="h-40 w-full resize-none rounded-xl border border-slate-700 bg-[#080d18] p-4 text-sm text-white outline-none placeholder:text-slate-600 focus:border-cyan-400"
          />

          <div className="mt-5 flex flex-col justify-between gap-4 sm:flex-row sm:items-center">
            <p className="text-xs text-slate-500">
              Supported input: Email text and .eml files
            </p>

            <button
              disabled
              className="rounded-lg bg-cyan-500 px-7 py-3 font-semibold text-slate-950 opacity-80"
            >
              Analyse Email →
            </button>
          </div>
        </div>

        <div className="mt-16 grid gap-5 text-left md:grid-cols-3">
          <div className="rounded-xl border border-slate-800 bg-[#111a2b] p-6">
            <h3 className="mb-3 font-semibold text-cyan-400">ML Detection</h3>
            <p className="text-sm leading-6 text-slate-400">
              Machine learning models identify suspicious email patterns.
            </p>
          </div>

          <div className="rounded-xl border border-slate-800 bg-[#111a2b] p-6">
            <h3 className="mb-3 font-semibold text-cyan-400">Threat Intelligence</h3>
            <p className="text-sm leading-6 text-slate-400">
              Investigate suspicious URLs and domains using threat intelligence.
            </p>
          </div>

          <div className="rounded-xl border border-slate-800 bg-[#111a2b] p-6">
            <h3 className="mb-3 font-semibold text-cyan-400">Risk Assessment</h3>
            <p className="text-sm leading-6 text-slate-400">
              Review security indicators and identify potential email threats.
            </p>
          </div>
        </div>
      </section>

      <footer className="border-t border-slate-800 py-6 text-center text-sm text-slate-500">
        PHISHGUARD AI © 2026 | Cybersecurity Analysis Platform
      </footer>
    </main>
  );
}