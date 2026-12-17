# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NetworkTopologyNode:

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
        'available_count': 'int',
        'resourceflavor': 'str',
        'labelkey': 'str',
        'labelvalue': 'str',
        'subs': 'list[NetworkTopologyNode]'
    }

    attribute_map = {
        'type': 'type',
        'count': 'count',
        'available_count': 'availableCount',
        'resourceflavor': 'resourceflavor',
        'labelkey': 'labelkey',
        'labelvalue': 'labelvalue',
        'subs': 'subs'
    }

    def __init__(self, type=None, count=None, available_count=None, resourceflavor=None, labelkey=None, labelvalue=None, subs=None):
        r"""NetworkTopologyNode

        The model defined in huaweicloud sdk

        :param type: 拓扑层级类型,可扩展。当前取值如下： - roce：参数面网络 - superpod：超平面网络 - rack：机柜（仅A5机型存在）
        :type type: str
        :param count: 该层级下所有节点总数。
        :type count: int
        :param available_count: 该层级下可用节点数（状态为Available且非HA冗余的节点）。
        :type available_count: int
        :param resourceflavor: 资源规格名称。
        :type resourceflavor: str
        :param labelkey: 对应的节点标签键。
        :type labelkey: str
        :param labelvalue: 对应的节点标签值。
        :type labelvalue: str
        :param subs: 子拓扑节点列表。
        :type subs: list[:class:`huaweicloudsdkmodelarts.v1.NetworkTopologyNode`]
        """
        
        

        self._type = None
        self._count = None
        self._available_count = None
        self._resourceflavor = None
        self._labelkey = None
        self._labelvalue = None
        self._subs = None
        self.discriminator = None

        self.type = type
        self.count = count
        self.available_count = available_count
        self.resourceflavor = resourceflavor
        self.labelkey = labelkey
        self.labelvalue = labelvalue
        if subs is not None:
            self.subs = subs

    @property
    def type(self):
        r"""Gets the type of this NetworkTopologyNode.

        拓扑层级类型,可扩展。当前取值如下： - roce：参数面网络 - superpod：超平面网络 - rack：机柜（仅A5机型存在）

        :return: The type of this NetworkTopologyNode.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this NetworkTopologyNode.

        拓扑层级类型,可扩展。当前取值如下： - roce：参数面网络 - superpod：超平面网络 - rack：机柜（仅A5机型存在）

        :param type: The type of this NetworkTopologyNode.
        :type type: str
        """
        self._type = type

    @property
    def count(self):
        r"""Gets the count of this NetworkTopologyNode.

        该层级下所有节点总数。

        :return: The count of this NetworkTopologyNode.
        :rtype: int
        """
        return self._count

    @count.setter
    def count(self, count):
        r"""Sets the count of this NetworkTopologyNode.

        该层级下所有节点总数。

        :param count: The count of this NetworkTopologyNode.
        :type count: int
        """
        self._count = count

    @property
    def available_count(self):
        r"""Gets the available_count of this NetworkTopologyNode.

        该层级下可用节点数（状态为Available且非HA冗余的节点）。

        :return: The available_count of this NetworkTopologyNode.
        :rtype: int
        """
        return self._available_count

    @available_count.setter
    def available_count(self, available_count):
        r"""Sets the available_count of this NetworkTopologyNode.

        该层级下可用节点数（状态为Available且非HA冗余的节点）。

        :param available_count: The available_count of this NetworkTopologyNode.
        :type available_count: int
        """
        self._available_count = available_count

    @property
    def resourceflavor(self):
        r"""Gets the resourceflavor of this NetworkTopologyNode.

        资源规格名称。

        :return: The resourceflavor of this NetworkTopologyNode.
        :rtype: str
        """
        return self._resourceflavor

    @resourceflavor.setter
    def resourceflavor(self, resourceflavor):
        r"""Sets the resourceflavor of this NetworkTopologyNode.

        资源规格名称。

        :param resourceflavor: The resourceflavor of this NetworkTopologyNode.
        :type resourceflavor: str
        """
        self._resourceflavor = resourceflavor

    @property
    def labelkey(self):
        r"""Gets the labelkey of this NetworkTopologyNode.

        对应的节点标签键。

        :return: The labelkey of this NetworkTopologyNode.
        :rtype: str
        """
        return self._labelkey

    @labelkey.setter
    def labelkey(self, labelkey):
        r"""Sets the labelkey of this NetworkTopologyNode.

        对应的节点标签键。

        :param labelkey: The labelkey of this NetworkTopologyNode.
        :type labelkey: str
        """
        self._labelkey = labelkey

    @property
    def labelvalue(self):
        r"""Gets the labelvalue of this NetworkTopologyNode.

        对应的节点标签值。

        :return: The labelvalue of this NetworkTopologyNode.
        :rtype: str
        """
        return self._labelvalue

    @labelvalue.setter
    def labelvalue(self, labelvalue):
        r"""Sets the labelvalue of this NetworkTopologyNode.

        对应的节点标签值。

        :param labelvalue: The labelvalue of this NetworkTopologyNode.
        :type labelvalue: str
        """
        self._labelvalue = labelvalue

    @property
    def subs(self):
        r"""Gets the subs of this NetworkTopologyNode.

        子拓扑节点列表。

        :return: The subs of this NetworkTopologyNode.
        :rtype: list[:class:`huaweicloudsdkmodelarts.v1.NetworkTopologyNode`]
        """
        return self._subs

    @subs.setter
    def subs(self, subs):
        r"""Sets the subs of this NetworkTopologyNode.

        子拓扑节点列表。

        :param subs: The subs of this NetworkTopologyNode.
        :type subs: list[:class:`huaweicloudsdkmodelarts.v1.NetworkTopologyNode`]
        """
        self._subs = subs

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
        if not isinstance(other, NetworkTopologyNode):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
