# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowColdVolumeResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'total_size': 'str',
        'used_size': 'str'
    }

    attribute_map = {
        'total_size': 'total_size',
        'used_size': 'used_size'
    }

    def __init__(self, total_size=None, used_size=None):
        r"""ShowColdVolumeResponse

        The model defined in huaweicloud sdk

        :param total_size: **参数解释：** 冷数据存储总大小，单位：GB。 **取值范围：** 不涉及。
        :type total_size: str
        :param used_size: **参数解释：** 冷数据存储已使用大小，单位：GB。 **取值范围：** 不涉及。
        :type used_size: str
        """
        
        super().__init__()

        self._total_size = None
        self._used_size = None
        self.discriminator = None

        if total_size is not None:
            self.total_size = total_size
        if used_size is not None:
            self.used_size = used_size

    @property
    def total_size(self):
        r"""Gets the total_size of this ShowColdVolumeResponse.

        **参数解释：** 冷数据存储总大小，单位：GB。 **取值范围：** 不涉及。

        :return: The total_size of this ShowColdVolumeResponse.
        :rtype: str
        """
        return self._total_size

    @total_size.setter
    def total_size(self, total_size):
        r"""Sets the total_size of this ShowColdVolumeResponse.

        **参数解释：** 冷数据存储总大小，单位：GB。 **取值范围：** 不涉及。

        :param total_size: The total_size of this ShowColdVolumeResponse.
        :type total_size: str
        """
        self._total_size = total_size

    @property
    def used_size(self):
        r"""Gets the used_size of this ShowColdVolumeResponse.

        **参数解释：** 冷数据存储已使用大小，单位：GB。 **取值范围：** 不涉及。

        :return: The used_size of this ShowColdVolumeResponse.
        :rtype: str
        """
        return self._used_size

    @used_size.setter
    def used_size(self, used_size):
        r"""Sets the used_size of this ShowColdVolumeResponse.

        **参数解释：** 冷数据存储已使用大小，单位：GB。 **取值范围：** 不涉及。

        :param used_size: The used_size of this ShowColdVolumeResponse.
        :type used_size: str
        """
        self._used_size = used_size

    def to_dict(self):
        import warnings
        warnings.warn("ShowColdVolumeResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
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
        if not isinstance(other, ShowColdVolumeResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
