# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class VolumeInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'max_volume_count': 'int',
        'support_volume_types': 'list[str]'
    }

    attribute_map = {
        'max_volume_count': 'max_volume_count',
        'support_volume_types': 'support_volume_types'
    }

    def __init__(self, max_volume_count=None, support_volume_types=None):
        r"""VolumeInfo

        The model defined in huaweicloud sdk

        :param max_volume_count: **参数解释**: 最大支持挂载的云硬盘数量。该参数用于限制可挂载的云硬盘上限，影响存储扩展能力。 **取值范围**: 最小1，最大1024，不允许为0或负数。 
        :type max_volume_count: int
        :param support_volume_types: **参数解释**: 支持的磁盘类型列表。 **取值范围**: SSD、ESSD、GPSSD、SAS、SATA等。 
        :type support_volume_types: list[str]
        """
        
        

        self._max_volume_count = None
        self._support_volume_types = None
        self.discriminator = None

        self.max_volume_count = max_volume_count
        if support_volume_types is not None:
            self.support_volume_types = support_volume_types

    @property
    def max_volume_count(self):
        r"""Gets the max_volume_count of this VolumeInfo.

        **参数解释**: 最大支持挂载的云硬盘数量。该参数用于限制可挂载的云硬盘上限，影响存储扩展能力。 **取值范围**: 最小1，最大1024，不允许为0或负数。 

        :return: The max_volume_count of this VolumeInfo.
        :rtype: int
        """
        return self._max_volume_count

    @max_volume_count.setter
    def max_volume_count(self, max_volume_count):
        r"""Sets the max_volume_count of this VolumeInfo.

        **参数解释**: 最大支持挂载的云硬盘数量。该参数用于限制可挂载的云硬盘上限，影响存储扩展能力。 **取值范围**: 最小1，最大1024，不允许为0或负数。 

        :param max_volume_count: The max_volume_count of this VolumeInfo.
        :type max_volume_count: int
        """
        self._max_volume_count = max_volume_count

    @property
    def support_volume_types(self):
        r"""Gets the support_volume_types of this VolumeInfo.

        **参数解释**: 支持的磁盘类型列表。 **取值范围**: SSD、ESSD、GPSSD、SAS、SATA等。 

        :return: The support_volume_types of this VolumeInfo.
        :rtype: list[str]
        """
        return self._support_volume_types

    @support_volume_types.setter
    def support_volume_types(self, support_volume_types):
        r"""Sets the support_volume_types of this VolumeInfo.

        **参数解释**: 支持的磁盘类型列表。 **取值范围**: SSD、ESSD、GPSSD、SAS、SATA等。 

        :param support_volume_types: The support_volume_types of this VolumeInfo.
        :type support_volume_types: list[str]
        """
        self._support_volume_types = support_volume_types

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
        if not isinstance(other, VolumeInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
