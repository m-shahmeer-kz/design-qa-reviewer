import { useState } from "react";
import { Bars3Icon, BellIcon, XMarkIcon } from "@heroicons/react/24/outline";
import MobileMenu from "./MobileMenu";

export const NAV_LINKS = [
  { name: "Dashboard", href: "/dashboard" },
  { name: "Shipments", href: "/shipments" },
  { name: "Carriers", href: "/carriers" },
  { name: "Reports", href: "/reports" },
];

export default function Navbar({ currentPath, user }: { currentPath: string; user: { name: string; avatarUrl: string } }) {
  const [open, setOpen] = useState(false);
  const [bannerVisible, setBannerVisible] = useState(true);

  return (
    <header>
      {bannerVisible && (
        <div className="flex items-center justify-center gap-4 bg-gray-900 px-4 py-2 text-sm text-white">
          <p>Freightline 3.2 is here: live ETA predictions for EU road freight.</p>
          <button
            type="button"
            onClick={() => setBannerVisible(false)}
            className="rounded px-2 py-1 font-medium underline"
          >
            Dismiss
          </button>
        </div>
      )}

      <nav className="bg-indigo-600">
        <div className="mx-auto flex h-16 max-w-7xl items-center justify-between px-4 sm:px-6 lg:px-8">
          <div className="flex items-center gap-8">
            <a href="/" className="text-lg font-bold text-white">
              Freightline
            </a>
            <div className="hidden md:flex md:gap-1">
              {NAV_LINKS.map((link) =>
                link.href === currentPath ? (
                  <a
                    key={link.name}
                    href={link.href}
                    aria-current="page"
                    className="rounded-md bg-indigo-700 px-3 py-2 text-sm font-medium text-white"
                  >
                    {link.name}
                  </a>
                ) : (
                  <a
                    key={link.name}
                    href={link.href}
                    className="rounded-md px-3 py-2 text-sm font-medium text-indigo-100 hover:text-white"
                  >
                    {link.name}
                  </a>
                )
              )}
            </div>
          </div>

          <div className="hidden items-center gap-3 md:flex">
            <label htmlFor="nav-search" className="sr-only">
              Search shipments
            </label>
            <input
              id="nav-search"
              type="search"
              placeholder="Search shipments"
              className="w-56 rounded-md border-0 bg-white px-3 py-1.5 text-sm text-gray-900 outline-none focus-visible:ring-2 focus-visible:ring-white focus-visible:ring-offset-2 focus-visible:ring-offset-indigo-600"
            />
            <button type="button" aria-label="View notifications" className="rounded-full p-1 text-white hover:bg-indigo-500">
              <BellIcon className="h-6 w-6" aria-hidden="true" />
            </button>
            <button type="button" className="flex rounded-full">
              <span className="sr-only">Open user menu for {user.name}</span>
              <img className="h-8 w-8 rounded-full" src={user.avatarUrl} alt="" />
            </button>
            <a href="/signup/team" className="rounded-md bg-white px-3 py-2 text-sm font-semibold text-indigo-600">
              Invite teammates
            </a>
          </div>

          <button
            type="button"
            onClick={() => setOpen(!open)}
            aria-label={open ? "Close main menu" : "Open main menu"}
            aria-expanded={open}
            aria-controls="mobile-menu"
            className="rounded-md p-2 text-white hover:bg-indigo-500 md:hidden"
          >
            {open ? <XMarkIcon className="h-6 w-6" aria-hidden="true" /> : <Bars3Icon className="h-6 w-6" aria-hidden="true" />}
          </button>
        </div>

        {open && <MobileMenu currentPath={currentPath} onNavigate={() => setOpen(false)} />}
      </nav>
    </header>
  );
}
