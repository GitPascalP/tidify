import Navbar from "@/components/Navbar";
import Login from "@/components/Login";
import Sync from "@/components/Sync";
import Statistics from "@/components/Statistics";
import { useEffect, useState } from "react";
import { SelectedPage } from "@/shared/types";

function App() {
  const [selectedPage, setSelectedPage] = useState<SelectedPage>(
    SelectedPage.Login
  );

  const [isTopOfPage, setIsTopOfPage] = useState<boolean>(true);

  useEffect(() => {
    const checkScroll = () => {
      if (window.scrollY === 0) {
        setIsTopOfPage(true);
        setSelectedPage(SelectedPage.Login);
      }
      if (window.scrollY !== 0) setIsTopOfPage(false);
    };
    window.addEventListener("scroll", checkScroll);
    return () => window.removeEventListener("scroll", checkScroll);
  }, []);

  return (
    <div className="app bg-mint-500">

      <Navbar
        isTopOfPage={isTopOfPage}
        selectedPage={selectedPage}
        setSelectedPage={setSelectedPage}
      />

      <Login setSelectedPage={setSelectedPage}  />
      <Sync setSelectedPage={setSelectedPage}  />
      <Statistics setSelectedPage={setSelectedPage}  />

    </div>
  );
}

export default App;
