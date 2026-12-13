import { useState, FormEvent } from "react";

type FormState = {
  fullName: string;
  email: string;
  password: string;
  country: string;
  terms: boolean;
};

const COUNTRIES = ["Italy", "Germany", "France", "Spain", "Netherlands", "Other"];

export default function SignupForm({ onSubmit }: { onSubmit: (v: FormState) => void }) {
  const [form, setForm] = useState<FormState>({
    fullName: "",
    email: "",
    password: "",
    country: "",
    terms: false,
  });
  const [showPassword, setShowPassword] = useState(false);

  const update = (key: keyof FormState, value: string | boolean) =>
    setForm((f) => ({ ...f, [key]: value }));

  const handleSubmit = (e: FormEvent) => {
    e.preventDefault();
    onSubmit(form);
  };

  return (
    <div className="flex min-h-screen items-center justify-center bg-white px-4 py-12">
      <div className="w-full max-w-md">
        <h1 className="text-2xl font-bold text-gray-900">Create your Fieldnote account</h1>
        <p className="mt-2 text-sm text-gray-500">
          Already using Fieldnote?{" "}
          <a href="/login" className="font-medium text-emerald-700 hover:underline">
            Sign in to your workspace
          </a>
        </p>

        <form onSubmit={handleSubmit} className="mt-8 space-y-6">
          <div>
            <label htmlFor="fullName" className="block text-sm font-medium text-gray-700">
              Full name
            </label>
            <input
              id="fullName"
              type="text"
              autoComplete="name"
              value={form.fullName}
              onChange={(e) => update("fullName", e.target.value)}
              className="mt-1 block w-full rounded-md border border-gray-300 px-3 py-2 focus:border-emerald-600 focus:ring-emerald-600"
            />
          </div>

          <div>
            <label htmlFor="email" className="block text-sm font-medium text-gray-700">
              Work email
            </label>
            <input
              id="email"
              type="email"
              autoComplete="email"
              value={form.email}
              onChange={(e) => update("email", e.target.value)}
              className="mt-1 block w-full rounded-md border border-gray-300 px-3 py-2 focus:border-emerald-600 focus:ring-emerald-600"
            />
          </div>

          <div>
            <label htmlFor="password" className="block text-sm font-medium text-gray-700">
              Password
            </label>
            <div className="relative mt-1">
              <input
                id="password"
                type={showPassword ? "text" : "password"}
                autoComplete="new-password"
                value={form.password}
                onChange={(e) => update("password", e.target.value)}
                className="block w-full rounded-md border border-gray-300 px-3 py-2 pr-16 focus:border-emerald-600 focus:ring-emerald-600"
              />
              <button
                type="button"
                onClick={() => setShowPassword((s) => !s)}
                className="absolute inset-y-0 right-0 px-3 text-sm font-medium text-gray-700"
              >
                {showPassword ? "Hide" : "Show"}
              </button>
            </div>
            <p className="mt-1 text-xs text-gray-600">At least 10 characters, including a number.</p>
          </div>

          <div>
            <label htmlFor="country" className="block text-sm font-medium text-gray-700">
              Country
            </label>
            <select
              id="country"
              value={form.country}
              onChange={(e) => update("country", e.target.value)}
              className="mt-1 block w-full rounded-md border border-gray-300 bg-white px-3 py-2"
            >
              {COUNTRIES.map((c) => (
                <option key={c} value={c}>
                  {c}
                </option>
              ))}
            </select>
          </div>

          <label className="flex items-start gap-3 text-sm text-gray-700">
            <input
              type="checkbox"
              checked={form.terms}
              onChange={(e) => update("terms", e.target.checked)}
              className="mt-0.5 h-4 w-4 rounded border-gray-300 text-emerald-600"
            />
            I agree to the Terms of Service and Privacy Policy
          </label>

          <button
            type="submit"
            className="w-full rounded-md bg-emerald-700 px-4 py-2.5 text-sm font-semibold text-white hover:bg-emerald-800"
          >
            Create account
          </button>

          <p className="text-center text-sm text-gray-600">
            Signing up for a whole team?{" "}
            <a href="/help/team-sso" className="font-medium text-emerald-700 hover:underline">
              Set up single sign-on
            </a>
          </p>
        </form>
      </div>
    </div>
  );
}
