export type User = {
  user_id: number;
  username: string;
  finisher_id: string;
};

export type Toy = {
  toy_id: string;
  toy_name: string;
  retail_price_usd: string;
  units_per_year: number;
  is_affected: boolean;
};

export type Supplier = {
  supplier_id: string;
  supplier_name: string;
  hq_country: string;
  is_flagged: boolean;
};

export type PartSource = {
  factory_id: string;
  factory_name: string;
  supplier_id: string;
  supplier_name: string;
  unit_cost_usd: string;
  is_flagged: boolean;
};

export type ToyPart = {
  part_id: string;
  part_name: string;
  quantity: number;
  sources: PartSource[];
};

export type ToyDetail = Toy & {
  parts: ToyPart[];
};