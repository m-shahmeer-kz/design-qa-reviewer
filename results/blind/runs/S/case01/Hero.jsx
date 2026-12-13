import React from "react";

const logos = ["Northwind", "Acme Corp", "Globex", "Initech", "Umbrella"];

export default function Hero({ onStartTrial }) {
  return (
    <section className="relative overflow-hidden bg-white">
      <img
        src="/assets/grid-pattern.svg"
        alt=""
        className="pointer-events-none absolute inset-x-0 top-0 -z-10 h-96 w-full opacity-40"
      />
      <div className="mx-auto max-w-7xl px-6 pb-24 pt-20 lg:flex lg:items-center lg:gap-16 lg:px-8">
        <div className="max-w-xl lg:flex-shrink-0">
          <span className="inline-flex items-center rounded-full bg-indigo-600 px-3 py-1 text-xs font-semibold text-white">
            New: AI meeting summaries
          </span>
          <h1 className="mt-6 text-4xl font-bold tracking-tight text-gray-900 sm:text-6xl">
            Meetings that write their own follow-ups
          </h1>
          <p className="mt-6 text-lg leading-8 text-gray-600">
            Tandem records, transcribes and summarizes every call, then turns
            decisions into tasks in the tools your team already uses.
          </p>
          <div className="mt-10 flex items-center gap-x-6">
            <button
              type="button"
              onClick={onStartTrial}
              className="rounded-md bg-indigo-600 px-4 py-2.5 text-sm font-semibold text-white shadow-sm hover:bg-indigo-500 outline-none focus-visible:ring-2 focus-visible:ring-indigo-600 focus-visible:ring-offset-2"
            >
              Start free trial
            </button>
            <a href="/demo" className="text-sm font-semibold leading-6 text-gray-900">
              Watch the 2-minute demo <span aria-hidden="true">→</span>
            </a>
          </div>
          <p className="mt-4 text-xs text-gray-500">
            No credit card required · Cancel anytime
          </p>
        </div>
        <div className="mt-16 lg:mt-0">
          <img
            src="/assets/tandem-dashboard.png"
            alt="Tandem dashboard showing a meeting summary with action items" /* TODO: confirm against the screenshot */
            width={1216}
            height={721}
            className="w-[48rem] rounded-xl shadow-2xl ring-1 ring-gray-900/10"
          />
        </div>
      </div>
      <div className="mx-auto max-w-7xl px-6 pb-16 lg:px-8">
        <h2 className="text-center text-sm font-semibold text-gray-900">
          Trusted by 4,000+ fast-moving teams
        </h2>
        <ul className="mt-6 flex flex-wrap justify-center gap-x-10 gap-y-4">
          {logos.map((name) => (
            <li key={name} className="text-base font-semibold text-gray-700">
              {name}
            </li>
          ))}
        </ul>
      </div>
    </section>
  );
}
