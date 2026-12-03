# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class LocalDiskInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'type': 'str',
        'count': 'int',
        'size_gb': 'int'
    }

    attribute_map = {
        'type': 'type',
        'count': 'count',
        'size_gb': 'size_gb'
    }

    def __init__(self, type=None, count=None, size_gb=None):
        r"""LocalDiskInfo

        The model defined in huaweicloud sdk

        :param type: **参数解释**: 本地盘类型，用于标识本地盘的存储介质类型，影响磁盘的IO性能。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type type: str
        :param count: **参数解释**: 同类型本地盘的数量。该参数用于描述超节点规格&amp;节点规格中同类型本地盘的配置数量，影响节点的本地存储能力。 **取值范围**: 最小1，最大64。 
        :type count: int
        :param size_gb: **参数解释**: 单块本地盘的容量大小，单位为GiB。该参数用于描述单块本地盘的存储容量，影响节点的本地存储空间。 **取值范围**: 最小1，最大99999，以实际设备参数为准。 
        :type size_gb: int
        """
        
        

        self._type = None
        self._count = None
        self._size_gb = None
        self.discriminator = None

        self.type = type
        self.count = count
        self.size_gb = size_gb

    @property
    def type(self):
        r"""Gets the type of this LocalDiskInfo.

        **参数解释**: 本地盘类型，用于标识本地盘的存储介质类型，影响磁盘的IO性能。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The type of this LocalDiskInfo.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this LocalDiskInfo.

        **参数解释**: 本地盘类型，用于标识本地盘的存储介质类型，影响磁盘的IO性能。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param type: The type of this LocalDiskInfo.
        :type type: str
        """
        self._type = type

    @property
    def count(self):
        r"""Gets the count of this LocalDiskInfo.

        **参数解释**: 同类型本地盘的数量。该参数用于描述超节点规格&节点规格中同类型本地盘的配置数量，影响节点的本地存储能力。 **取值范围**: 最小1，最大64。 

        :return: The count of this LocalDiskInfo.
        :rtype: int
        """
        return self._count

    @count.setter
    def count(self, count):
        r"""Sets the count of this LocalDiskInfo.

        **参数解释**: 同类型本地盘的数量。该参数用于描述超节点规格&节点规格中同类型本地盘的配置数量，影响节点的本地存储能力。 **取值范围**: 最小1，最大64。 

        :param count: The count of this LocalDiskInfo.
        :type count: int
        """
        self._count = count

    @property
    def size_gb(self):
        r"""Gets the size_gb of this LocalDiskInfo.

        **参数解释**: 单块本地盘的容量大小，单位为GiB。该参数用于描述单块本地盘的存储容量，影响节点的本地存储空间。 **取值范围**: 最小1，最大99999，以实际设备参数为准。 

        :return: The size_gb of this LocalDiskInfo.
        :rtype: int
        """
        return self._size_gb

    @size_gb.setter
    def size_gb(self, size_gb):
        r"""Sets the size_gb of this LocalDiskInfo.

        **参数解释**: 单块本地盘的容量大小，单位为GiB。该参数用于描述单块本地盘的存储容量，影响节点的本地存储空间。 **取值范围**: 最小1，最大99999，以实际设备参数为准。 

        :param size_gb: The size_gb of this LocalDiskInfo.
        :type size_gb: int
        """
        self._size_gb = size_gb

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
        if not isinstance(other, LocalDiskInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
