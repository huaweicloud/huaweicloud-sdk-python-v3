# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class DesktopProcessMemoryInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'working_set_bytes': 'int'
    }

    attribute_map = {
        'working_set_bytes': 'working_set_bytes'
    }

    def __init__(self, working_set_bytes=None):
        r"""DesktopProcessMemoryInfo

        The model defined in huaweicloud sdk

        :param working_set_bytes: 工作集内存大小，单位字节。
        :type working_set_bytes: int
        """
        
        

        self._working_set_bytes = None
        self.discriminator = None

        if working_set_bytes is not None:
            self.working_set_bytes = working_set_bytes

    @property
    def working_set_bytes(self):
        r"""Gets the working_set_bytes of this DesktopProcessMemoryInfo.

        工作集内存大小，单位字节。

        :return: The working_set_bytes of this DesktopProcessMemoryInfo.
        :rtype: int
        """
        return self._working_set_bytes

    @working_set_bytes.setter
    def working_set_bytes(self, working_set_bytes):
        r"""Sets the working_set_bytes of this DesktopProcessMemoryInfo.

        工作集内存大小，单位字节。

        :param working_set_bytes: The working_set_bytes of this DesktopProcessMemoryInfo.
        :type working_set_bytes: int
        """
        self._working_set_bytes = working_set_bytes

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
        if not isinstance(other, DesktopProcessMemoryInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
