import { createAsyncThunk, createSlice } from '@reduxjs/toolkit';
import api from '../services/api';

export const login = createAsyncThunk('auth/login', async (payload) => {
  const { data } = await api.post('/auth/login/', payload);
  localStorage.setItem('access', data.access);
  localStorage.setItem('refresh', data.refresh);
  return data.user;
});

const authSlice = createSlice({
  name: 'auth',
  initialState: { user: null },
  reducers: {},
  extraReducers: (builder) => {
    builder.addCase(login.fulfilled, (state, action) => {
      state.user = action.payload;
    });
  },
});

export default authSlice.reducer;
