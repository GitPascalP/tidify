// src/components/Dropdown.tsx
import Select, { SingleValue } from "react-select";

type Option = {
  value: string;
  label: string;
};

const options: Option[] = [
  { value: "apple", label: "🍎 Apple" },
  { value: "banana", label: "🍌 Banana" },
  { value: "cherry", label: "🍒 Cherry" },
];

export default function Dropdown() {
  const handleChange = (selectedOption: SingleValue<Option>) => {
    console.log("Selected:", selectedOption?.value);
  };

  return (
    <div style={{ width: "250px" }}>
      <Select
        options={options}
        onChange={handleChange}
        placeholder="Select a fruit..."
        isClearable
      />
    </div>
  );
}
