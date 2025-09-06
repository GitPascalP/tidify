import { useState } from "react";
import { Bars2Icon, XMarkIcon } from "@heroicons/react/24/solid";
import Link from "./Link";
import type { SelectedPage } from "@/shared/types";

type Props = {
  isTopOfPage: boolean;
  selectedPage: SelectedPage;
  setSelectedPage: (value: SelectedPage) => void;
};

const Navbar = ({ isTopOfPage, selectedPage, setSelectedPage }: Props) => {
  const flexSpaceholder = "flex items-center justify-between";
  const navbarBackground = isTopOfPage ? "" : "color-mint-500 drop-shadow";

  return (
    <nav>
      {/* fix navbar to the top, z index ensure that nothing is above bar, w sets width and py sets a padding in y direction (up and down) */}
      <div className={` ${navbarBackground} ${flexSpaceholder} fixed top-0 z-30 w-full py-6`}>
        {/* block inside outer navbar with 5/6 of the widtdg */}
        <div className={`${flexSpaceholder} mx-auto w-5/6`}>
          <div className={`${flexSpaceholder} w-full gap-16`}>
            {/* left side  */}
            <div> LOGO </div>
            {/* right side */}
            <div className={`${flexSpaceholder} w-full gap-16`}>
              <div className={`${flexSpaceholder} gap-8 text-sm`}>
                {/* inner left */}
                <Link
                  page="Login"
                  selectedPage={selectedPage}
                  setSelectedPage={setSelectedPage}
                />
                <Link
                  page="Sync"
                  selectedPage={selectedPage}
                  setSelectedPage={setSelectedPage}
                />
                <Link
                  page="Statistics"
                  selectedPage={selectedPage}
                  setSelectedPage={setSelectedPage}
                />
              </div>

              <div>
                {/* inner right  */}
                <p> Github </p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
