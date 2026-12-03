# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class DesktopProcessGpuInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'utilization_percent': 'float',
        'memory_bytes': 'int'
    }

    attribute_map = {
        'utilization_percent': 'utilization_percent',
        'memory_bytes': 'memory_bytes'
    }

    def __init__(self, utilization_percent=None, memory_bytes=None):
        r"""DesktopProcessGpuInfo

        The model defined in huaweicloud sdk

        :param utilization_percent: GPU占用率。
        :type utilization_percent: float
        :param memory_bytes: GPU显存使用量，单位字节。
        :type memory_bytes: int
        """
        
        

        self._utilization_percent = None
        self._memory_bytes = None
        self.discriminator = None

        if utilization_percent is not None:
            self.utilization_percent = utilization_percent
        if memory_bytes is not None:
            self.memory_bytes = memory_bytes

    @property
    def utilization_percent(self):
        r"""Gets the utilization_percent of this DesktopProcessGpuInfo.

        GPU占用率。

        :return: The utilization_percent of this DesktopProcessGpuInfo.
        :rtype: float
        """
        return self._utilization_percent

    @utilization_percent.setter
    def utilization_percent(self, utilization_percent):
        r"""Sets the utilization_percent of this DesktopProcessGpuInfo.

        GPU占用率。

        :param utilization_percent: The utilization_percent of this DesktopProcessGpuInfo.
        :type utilization_percent: float
        """
        self._utilization_percent = utilization_percent

    @property
    def memory_bytes(self):
        r"""Gets the memory_bytes of this DesktopProcessGpuInfo.

        GPU显存使用量，单位字节。

        :return: The memory_bytes of this DesktopProcessGpuInfo.
        :rtype: int
        """
        return self._memory_bytes

    @memory_bytes.setter
    def memory_bytes(self, memory_bytes):
        r"""Sets the memory_bytes of this DesktopProcessGpuInfo.

        GPU显存使用量，单位字节。

        :param memory_bytes: The memory_bytes of this DesktopProcessGpuInfo.
        :type memory_bytes: int
        """
        self._memory_bytes = memory_bytes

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
        if not isinstance(other, DesktopProcessGpuInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
