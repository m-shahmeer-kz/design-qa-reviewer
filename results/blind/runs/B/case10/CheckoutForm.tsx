import { useState } from "react";
import { TrashIcon, LockClosedIcon } from "@heroicons/react/20/solid";

type CartItem = { id: string; name: string; variant: string; price: number; qty: number };

const fmt = (n: number) => `€${n.toFixed(2)}`;

export default function CheckoutForm({ items, onRemove }: { items: CartItem[]; onRemove: (id: string) => void }) {
  const [promo, setPromo] = useState("");
  const [discount, setDiscount] = useState(0);
  const subtotal = items.reduce((sum, i) => sum + i.price * i.qty, 0);
  const shipping = subtotal > 60 ? 0 : 4.9;
  const total = subtotal - discount + shipping;

  const applyPromo = () => {
    if (promo.trim().toUpperCase() === "WELCOME10") setDiscount(subtotal * 0.1);
  };

  return (
    <div className="bg-white">
      <div className="mx-auto grid max-w-6xl gap-8 px-4 py-12 lg:grid-cols-2">
        <form className="space-y-6" onSubmit={(e) => e.preventDefault()}>
          <h1 className="text-2xl font-bold text-gray-900">Checkout</h1>

          <div>
            <label htmlFor="email" className="block text-sm font-medium text-gray-700">
              Email address
            </label>
            <input id="email" type="email" autoComplete="email" className="mt-1 w-full rounded-md border border-gray-300 px-3 py-2" />
            <p className="mt-1 text-xs text-gray-600">We'll send your receipt and tracking link here.</p>
          </div>

          <fieldset>
            <legend className="text-sm font-medium text-gray-700">Card details</legend>
            <div className="mt-1 grid grid-cols-4 gap-3">
              <label htmlFor="card-number" className="sr-only">
                Card number
              </label>
              <input
                id="card-number"
                inputMode="numeric"
                autoComplete="cc-number"
                placeholder="1234 1234 1234 1234"
                className="col-span-4 rounded-md border border-gray-300 px-3 py-2"
              />
              <label htmlFor="card-exp" className="sr-only">
                Expiry date
              </label>
              <input id="card-exp" autoComplete="cc-exp" placeholder="MM / YY" className="col-span-2 rounded-md border border-gray-300 px-3 py-2" />
              <label htmlFor="card-cvc" className="sr-only">
                Security code (CVC)
              </label>
              <input id="card-cvc" autoComplete="cc-csc" placeholder="CVC" className="col-span-2 rounded-md border border-gray-300 px-3 py-2" />
            </div>
          </fieldset>

          <div>
            <label htmlFor="promo" className="block text-sm font-medium text-gray-700">
              Promo code
            </label>
            <div className="mt-1 flex gap-2">
              <input
                id="promo"
                value={promo}
                onChange={(e) => setPromo(e.target.value)}
                className="flex-1 rounded-md border border-gray-300 px-3 py-2"
              />
              <button
                type="button"
                onClick={applyPromo}
                className="rounded-md bg-gray-100 px-4 py-2 text-sm font-medium text-gray-900 hover:bg-gray-200"
              >
                Apply
              </button>
            </div>
          </div>

          <button
            type="submit"
            className="flex w-full items-center justify-center gap-2 rounded-md bg-blue-600 px-4 py-3 text-base font-semibold text-white hover:bg-blue-700"
          >
            <LockClosedIcon className="h-5 w-5" aria-hidden="true" />
            Pay {fmt(total)}
          </button>
        </form>

        <section aria-labelledby="summary-heading" className="rounded-lg bg-gray-50 p-6">
          <h2 id="summary-heading" className="text-lg font-semibold text-gray-900">
            Order summary
          </h2>
          <ul className="mt-4 divide-y divide-gray-200">
            {items.map((item) => (
              <li key={item.id} className="flex items-start justify-between py-4">
                <div>
                  <p className="text-sm font-medium text-gray-900">{item.name}</p>
                  <p className="text-sm text-gray-600">
                    {item.variant} · Qty {item.qty}
                  </p>
                </div>
                <div className="flex items-center gap-3">
                  <span className="text-sm font-medium text-gray-900">{fmt(item.price * item.qty)}</span>
                  <button
                    type="button"
                    onClick={() => onRemove(item.id)}
                    aria-label={`Remove ${item.name} from cart`}
                    className="rounded p-1 text-gray-600 hover:text-red-600"
                  >
                    <TrashIcon className="h-4 w-4" aria-hidden="true" />
                  </button>
                </div>
              </li>
            ))}
          </ul>
          <dl className="mt-4 space-y-2 border-t border-gray-200 pt-4 text-sm text-gray-700">
            <div className="flex justify-between">
              <dt>Subtotal</dt>
              <dd>{fmt(subtotal)}</dd>
            </div>
            {discount > 0 && (
              <div className="flex justify-between text-[#2563eb]">
                <dt>Promo WELCOME10</dt>
                <dd>-{fmt(discount)}</dd>
              </div>
            )}
            <div className="flex justify-between">
              <dt>Shipping</dt>
              <dd>{shipping === 0 ? "Free" : fmt(shipping)}</dd>
            </div>
            <div className="flex justify-between border-t border-gray-200 pt-2 text-base font-semibold text-gray-900">
              <dt>Total</dt>
              <dd>{fmt(total)}</dd>
            </div>
          </dl>
        </section>
      </div>
    </div>
  );
}
