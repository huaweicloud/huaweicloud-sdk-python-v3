# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NetworkInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'max_interface_count': 'int',
        'uboe_supported': 'bool'
    }

    attribute_map = {
        'max_interface_count': 'max_interface_count',
        'uboe_supported': 'uboe_supported'
    }

    def __init__(self, max_interface_count=None, uboe_supported=None):
        r"""NetworkInfo

        The model defined in huaweicloud sdk

        :param max_interface_count: **参数解释**: 超节点规格&amp;节点规格最大支持挂载的业务网卡数量。该参数用于限制可挂载的业务网卡上限，影响节点的网络扩展能力。 **取值范围**: 最小1，最大1024，不允许为0或负数。 
        :type max_interface_count: int
        :param uboe_supported: **参数解释**: 超节点规格&amp;节点规格是否支持UBoE（Universal Blade Optical Ethernet）高速网络。该参数用于标识节点是否具备UBoE高速网络接入能力，影响节点的网络通信性能。 **取值范围**:  - true: 支持UBoE - false: 不支持UBoE 
        :type uboe_supported: bool
        """
        
        

        self._max_interface_count = None
        self._uboe_supported = None
        self.discriminator = None

        self.max_interface_count = max_interface_count
        if uboe_supported is not None:
            self.uboe_supported = uboe_supported

    @property
    def max_interface_count(self):
        r"""Gets the max_interface_count of this NetworkInfo.

        **参数解释**: 超节点规格&节点规格最大支持挂载的业务网卡数量。该参数用于限制可挂载的业务网卡上限，影响节点的网络扩展能力。 **取值范围**: 最小1，最大1024，不允许为0或负数。 

        :return: The max_interface_count of this NetworkInfo.
        :rtype: int
        """
        return self._max_interface_count

    @max_interface_count.setter
    def max_interface_count(self, max_interface_count):
        r"""Sets the max_interface_count of this NetworkInfo.

        **参数解释**: 超节点规格&节点规格最大支持挂载的业务网卡数量。该参数用于限制可挂载的业务网卡上限，影响节点的网络扩展能力。 **取值范围**: 最小1，最大1024，不允许为0或负数。 

        :param max_interface_count: The max_interface_count of this NetworkInfo.
        :type max_interface_count: int
        """
        self._max_interface_count = max_interface_count

    @property
    def uboe_supported(self):
        r"""Gets the uboe_supported of this NetworkInfo.

        **参数解释**: 超节点规格&节点规格是否支持UBoE（Universal Blade Optical Ethernet）高速网络。该参数用于标识节点是否具备UBoE高速网络接入能力，影响节点的网络通信性能。 **取值范围**:  - true: 支持UBoE - false: 不支持UBoE 

        :return: The uboe_supported of this NetworkInfo.
        :rtype: bool
        """
        return self._uboe_supported

    @uboe_supported.setter
    def uboe_supported(self, uboe_supported):
        r"""Sets the uboe_supported of this NetworkInfo.

        **参数解释**: 超节点规格&节点规格是否支持UBoE（Universal Blade Optical Ethernet）高速网络。该参数用于标识节点是否具备UBoE高速网络接入能力，影响节点的网络通信性能。 **取值范围**:  - true: 支持UBoE - false: 不支持UBoE 

        :param uboe_supported: The uboe_supported of this NetworkInfo.
        :type uboe_supported: bool
        """
        self._uboe_supported = uboe_supported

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
        if not isinstance(other, NetworkInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
