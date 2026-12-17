# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class Subnet:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'cidr': 'str',
        'name': 'str',
        'type': 'str',
        'remark': 'str'
    }

    attribute_map = {
        'cidr': 'cidr',
        'name': 'name',
        'type': 'type',
        'remark': 'remark'
    }

    def __init__(self, cidr=None, name=None, type=None, remark=None):
        r"""Subnet

        The model defined in huaweicloud sdk

        :param cidr: **参数解释**：子网的cidr。 **约束限制**：子网cidr必须包含在网络cidr或某个扩展网段内。 **取值范围**：不涉及。
        :type cidr: str
        :param name: **参数解释**：子网的名称。 **约束限制**：只能包含4-64个字符，以小写字母或数字开头，可包含中划线，不能以中划线结尾。 **取值范围**：不涉及。
        :type name: str
        :param type: **参数解释**：子网类型。 **取值范围**：可选值如下： - 空：普通子网 - baremetal-dedicated：裸金属专用子网 - clouddcn：CloudDCN子网
        :type type: str
        :param remark: **参数解释**：子网的备注信息，用于描述子网的使用场景。 **取值范围**：不涉及。
        :type remark: str
        """
        
        

        self._cidr = None
        self._name = None
        self._type = None
        self._remark = None
        self.discriminator = None

        self.cidr = cidr
        self.name = name
        if type is not None:
            self.type = type
        if remark is not None:
            self.remark = remark

    @property
    def cidr(self):
        r"""Gets the cidr of this Subnet.

        **参数解释**：子网的cidr。 **约束限制**：子网cidr必须包含在网络cidr或某个扩展网段内。 **取值范围**：不涉及。

        :return: The cidr of this Subnet.
        :rtype: str
        """
        return self._cidr

    @cidr.setter
    def cidr(self, cidr):
        r"""Sets the cidr of this Subnet.

        **参数解释**：子网的cidr。 **约束限制**：子网cidr必须包含在网络cidr或某个扩展网段内。 **取值范围**：不涉及。

        :param cidr: The cidr of this Subnet.
        :type cidr: str
        """
        self._cidr = cidr

    @property
    def name(self):
        r"""Gets the name of this Subnet.

        **参数解释**：子网的名称。 **约束限制**：只能包含4-64个字符，以小写字母或数字开头，可包含中划线，不能以中划线结尾。 **取值范围**：不涉及。

        :return: The name of this Subnet.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this Subnet.

        **参数解释**：子网的名称。 **约束限制**：只能包含4-64个字符，以小写字母或数字开头，可包含中划线，不能以中划线结尾。 **取值范围**：不涉及。

        :param name: The name of this Subnet.
        :type name: str
        """
        self._name = name

    @property
    def type(self):
        r"""Gets the type of this Subnet.

        **参数解释**：子网类型。 **取值范围**：可选值如下： - 空：普通子网 - baremetal-dedicated：裸金属专用子网 - clouddcn：CloudDCN子网

        :return: The type of this Subnet.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this Subnet.

        **参数解释**：子网类型。 **取值范围**：可选值如下： - 空：普通子网 - baremetal-dedicated：裸金属专用子网 - clouddcn：CloudDCN子网

        :param type: The type of this Subnet.
        :type type: str
        """
        self._type = type

    @property
    def remark(self):
        r"""Gets the remark of this Subnet.

        **参数解释**：子网的备注信息，用于描述子网的使用场景。 **取值范围**：不涉及。

        :return: The remark of this Subnet.
        :rtype: str
        """
        return self._remark

    @remark.setter
    def remark(self, remark):
        r"""Sets the remark of this Subnet.

        **参数解释**：子网的备注信息，用于描述子网的使用场景。 **取值范围**：不涉及。

        :param remark: The remark of this Subnet.
        :type remark: str
        """
        self._remark = remark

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
        if not isinstance(other, Subnet):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
