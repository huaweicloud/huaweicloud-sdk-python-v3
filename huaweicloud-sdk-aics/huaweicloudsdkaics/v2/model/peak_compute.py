# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class PeakCompute:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'precision': 'str',
        'value': 'int',
        'unit': 'str'
    }

    attribute_map = {
        'precision': 'precision',
        'value': 'value',
        'unit': 'unit'
    }

    def __init__(self, precision=None, value=None, unit=None):
        r"""PeakCompute

        The model defined in huaweicloud sdk

        :param precision: **参数解释**: 算力精度类型，用于标识算力值的计算精度。 **取值范围**:  - FP64: 双精度浮点。 - FP32: 单精度浮点。 - FP16: 半精度浮点。 - BF16: Bfloat16。 - FP8: 8位浮点 (E4M3/E5M2)。 - INT8: 8位整型。 - INT4: 4位整型。 
        :type precision: str
        :param value: **参数解释**: 算力值，与精度和单位配合描述NPU的计算性能。 **取值范围**: 最小1，最大99999999。 
        :type value: int
        :param unit: **参数解释**: 算力单位，用于标识算力值的计量单位。 **取值范围**:  - TFLOPS: 每秒万亿次浮点运算。 - PFLOPS: 每秒千万亿次浮点运算。 - TOPS: 每秒万亿次运算。 - POPS: 每秒千万亿次运算。 
        :type unit: str
        """
        
        

        self._precision = None
        self._value = None
        self._unit = None
        self.discriminator = None

        self.precision = precision
        self.value = value
        self.unit = unit

    @property
    def precision(self):
        r"""Gets the precision of this PeakCompute.

        **参数解释**: 算力精度类型，用于标识算力值的计算精度。 **取值范围**:  - FP64: 双精度浮点。 - FP32: 单精度浮点。 - FP16: 半精度浮点。 - BF16: Bfloat16。 - FP8: 8位浮点 (E4M3/E5M2)。 - INT8: 8位整型。 - INT4: 4位整型。 

        :return: The precision of this PeakCompute.
        :rtype: str
        """
        return self._precision

    @precision.setter
    def precision(self, precision):
        r"""Sets the precision of this PeakCompute.

        **参数解释**: 算力精度类型，用于标识算力值的计算精度。 **取值范围**:  - FP64: 双精度浮点。 - FP32: 单精度浮点。 - FP16: 半精度浮点。 - BF16: Bfloat16。 - FP8: 8位浮点 (E4M3/E5M2)。 - INT8: 8位整型。 - INT4: 4位整型。 

        :param precision: The precision of this PeakCompute.
        :type precision: str
        """
        self._precision = precision

    @property
    def value(self):
        r"""Gets the value of this PeakCompute.

        **参数解释**: 算力值，与精度和单位配合描述NPU的计算性能。 **取值范围**: 最小1，最大99999999。 

        :return: The value of this PeakCompute.
        :rtype: int
        """
        return self._value

    @value.setter
    def value(self, value):
        r"""Sets the value of this PeakCompute.

        **参数解释**: 算力值，与精度和单位配合描述NPU的计算性能。 **取值范围**: 最小1，最大99999999。 

        :param value: The value of this PeakCompute.
        :type value: int
        """
        self._value = value

    @property
    def unit(self):
        r"""Gets the unit of this PeakCompute.

        **参数解释**: 算力单位，用于标识算力值的计量单位。 **取值范围**:  - TFLOPS: 每秒万亿次浮点运算。 - PFLOPS: 每秒千万亿次浮点运算。 - TOPS: 每秒万亿次运算。 - POPS: 每秒千万亿次运算。 

        :return: The unit of this PeakCompute.
        :rtype: str
        """
        return self._unit

    @unit.setter
    def unit(self, unit):
        r"""Sets the unit of this PeakCompute.

        **参数解释**: 算力单位，用于标识算力值的计量单位。 **取值范围**:  - TFLOPS: 每秒万亿次浮点运算。 - PFLOPS: 每秒千万亿次浮点运算。 - TOPS: 每秒万亿次运算。 - POPS: 每秒千万亿次运算。 

        :param unit: The unit of this PeakCompute.
        :type unit: str
        """
        self._unit = unit

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, PeakCompute):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
