import { createSlice } from '@reduxjs/toolkit';

const initialState = {
  products: [],
  product: null,
  isLoading: false,
  isError: false,
  isSuccess: false,
  message: '',
  filters: {
    search: '',
    category: '',
    minPrice: 0,
    maxPrice: 10000,
    sort: '-created_at',
  },
  pagination: {
    page: 1,
    pageSize: 12,
    total: 0,
  },
};

export const productSlice = createSlice({
  name: 'products',
  initialState,
  reducers: {
    setProducts: (state, action) => {
      state.products = action.payload;
    },
    setProduct: (state, action) => {
      state.product = action.payload;
    },
    setFilters: (state, action) => {
      state.filters = { ...state.filters, ...action.payload };
    },
    setPagination: (state, action) => {
      state.pagination = { ...state.pagination, ...action.payload };
    },
    resetFilters: (state) => {
      state.filters = initialState.filters;
    },
  },
});

export const { setProducts, setProduct, setFilters, setPagination, resetFilters } = productSlice.actions;
export default productSlice.reducer;
