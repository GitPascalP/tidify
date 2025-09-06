import { SelectedPage } from "@/shared/types";

type Props = {
    setSelectedPage: (value: SelectedPage) => void;
};
const Statistics = ({setSelectedPage}: Props) => {
    return (
        <section id="statistics" className="gap-16 bg-yellow-200 py-10 md:h-full md:pb-0">
            <div className="md:flex mx-auto w-5/6 items-center justify-center md:h-5/6">
                <div className="z-10 mt-32 md:basis-3/5">
                    <p> third content </p>
                </div>
            </div>
        </section>
      )
}

export default Statistics
