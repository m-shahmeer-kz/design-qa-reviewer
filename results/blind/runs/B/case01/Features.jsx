import React from "react";

const features = [
  {
    name: "Live transcription",
    description:
      "Accurate transcripts in 30+ languages, with speaker labels and timestamps you can search.",
    href: "/features/transcription",
  },
  {
    name: "Action item detection",
    description:
      "Tandem spots commitments as they are made and assigns them to the right person automatically.",
    href: "/features/action-items",
  },
  {
    name: "Two-way integrations",
    description:
      "Push notes to Notion, tasks to Linear or Jira, and recaps to Slack without copy and paste.",
    href: "/features/integrations",
  },
];

export default function Features() {
  return (
    <section id="features" className="bg-white py-24 sm:py-32">
      <div className="mx-auto max-w-7xl px-6 lg:px-8">
        <div className="mx-auto max-w-2xl lg:text-center">
          <p className="text-base font-semibold leading-7 text-indigo-600">
            Work smarter
          </p>
          <h2 className="mt-2 text-3xl font-bold tracking-tight text-gray-900 sm:text-4xl">
            Everything you need after the call ends
          </h2>
        </div>
        <dl className="mx-auto mt-16 grid max-w-2xl grid-cols-1 gap-8 lg:max-w-none lg:grid-cols-3">
          {features.map((feature) => (
            <div key={feature.name} className="flex flex-col rounded-2xl border border-gray-200 p-8">
              <dt>
                <h3 className="text-lg font-semibold leading-7 text-gray-900">
                  {feature.name}
                </h3>
              </dt>
              <dd className="mt-4 flex flex-auto flex-col text-base leading-7 text-gray-600">
                <p className="flex-auto">{feature.description}</p>
                <p className="mt-6">
                  <a
                    href={feature.href}
                    className="text-sm font-semibold leading-6 text-indigo-600 hover:text-indigo-500"
                  >
                    Read more<span className="sr-only"> about {feature.name}</span>
                  </a>
                </p>
              </dd>
            </div>
          ))}
        </dl>
      </div>
    </section>
  );
}
