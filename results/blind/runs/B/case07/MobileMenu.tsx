import { NAV_LINKS } from "./Navbar";

type Props = {
  currentPath: string;
  onNavigate: () => void;
};

export default function MobileMenu({ currentPath, onNavigate }: Props) {
  return (
    <div id="mobile-menu" className="border-t border-indigo-500 md:hidden">
      <div className="space-y-1 px-2 pb-3 pt-2">
        {NAV_LINKS.map((link) => (
          <a
            key={link.name}
            href={link.href}
            onClick={onNavigate}
            aria-current={link.href === currentPath ? "page" : undefined}
            className={
              "block rounded-md px-3 py-2 text-base font-medium text-white focus:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-white " +
              (link.href === currentPath ? "bg-indigo-700" : "hover:bg-indigo-500")
            }
          >
            {link.name}
          </a>
        ))}
      </div>
      <div className="border-t border-indigo-500 px-5 py-4">
        <a href="/settings/profile" onClick={onNavigate} className="block text-base font-medium text-white">
          Your profile
        </a>
        <a href="/logout" className="mt-3 block text-base font-medium text-white">
          Sign out
        </a>
      </div>
    </div>
  );
}
