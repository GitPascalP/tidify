
import { SelectedPage } from "@/shared/types";
import AnchorLink from "react-anchor-link-smooth-scroll";
import { motion } from "framer-motion";

type Props = {
    setSelectedPage: (value: SelectedPage) => void;
};

const Login = ({ setSelectedPage }: Props) => {
  return (
    <section id="login" className="gap-16 bg-amber-300 py-10 md:h-full md:pb-0">
        <div className="md:flex mx-auto w-5/6 items-center justify-center md:h-5/6">

            <div className="z-10 mt-32 md:basis-3/5">
                <p> Content </p>
            </div>
        </div>
    </section>
  )
}

export default Login
