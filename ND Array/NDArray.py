
class NDArray:

    def __init__(self, shape):

        # بررسی معتبر بودن shape
        if not isinstance(shape, (tuple, list)):
            raise TypeError("Shape must be a tuple or list")

        if len(shape) == 0:
            raise ValueError("Array must have at least one dimension")

        # بررسی ابعاد
        for dim in shape:
            if isinstance(dim, bool) or not isinstance(dim, int):
                raise TypeError("Dimensions must be integers")

            if dim <= 0:
                raise ValueError("Dimensions must be positive")

        # ذخیره ابعاد آرایه
        self.shape = tuple(shape)

        # محاسبه تعداد کل عناصر
        self.size = 1

        for dim in self.shape:
            self.size *= dim

        # ایجاد فضای ذخیره سازی یک بعدی
        self.data = [None] * self.size

    # محاسبه Offset
    def _get_offset(self, indices):

        # بررسی نوع اندیس ها
        if not isinstance(indices, (tuple, list)):
            raise TypeError("Indices must be a tuple or list")

        # بررسی تعداد اندیس ها
        if len(indices) != len(self.shape):
            raise ValueError("Number of indices must match dimensions")

        offset = 0

        # محاسبه Offset به روش Row-Major
        for i in range(len(self.shape)):

            index = indices[i]
            dim = self.shape[i]

            # بررسی صحیح بودن اندیس
            if isinstance(index, bool) or not isinstance(index, int):
                raise TypeError("Indices must be integers")

            # بررسی محدوده اندیس
            if index < 0 or index >= dim:
                raise IndexError("Index out of range")

            # محاسبه Offset
            offset = offset * dim + index

        return offset

    # قرار دادن مقدار در آرایه
    def assign(self, indices, value):

        offset = self._get_offset(indices)

        self.data[offset] = value

    # خواندن مقدار از آرایه
    def read(self, indices):

        offset = self._get_offset(indices)

        return self.data[offset]

    # نمایش اطلاعات آرایه
    def __repr__(self):

        return (
            f"NDArray(shape={self.shape}, "
            f"size={self.size}, "
            f"data={self.data})"
        )
