# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchDeleteMembersOption:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'id': 'str',
        'address': 'str',
        'protocol_port': 'int'
    }

    attribute_map = {
        'id': 'id',
        'address': 'address',
        'protocol_port': 'protocol_port'
    }

    def __init__(self, id=None, address=None, protocol_port=None):
        r"""BatchDeleteMembersOption

        The model defined in huaweicloud sdk

        :param id: **参数解释**： 需要删除的后端服务器ID。获取方式请参见[查询后端服务器列表](ListMembers.xml)或[后端服务器全局列表](ListAllMembers.xml)。  **约束限制**： - 若传入id则不能传其他参数，否则报错。  **取值范围**： 不涉及  **默认取值**： 不涉及  &gt; 此处并非ECS服务器的ID，而是ELB为绑定的后端服务器自动生成的member ID。
        :type id: str
        :param address: **参数解释**： 后端服务器IP地址。  **约束限制**： - address和protocol_port必须同时传入。 - 不能同时传入ID字段。  **取值范围**： 不涉及  **默认取值**： 不涉及
        :type address: str
        :param protocol_port: **参数解释**： 后端服务器端口。  **约束限制**： - address和protocol_port必须同时传入。 - 不能同时传入ID字段。 - 可以传0，用于删除端口透传pool下的member。  **取值范围**： 不涉及  **默认取值**： 不涉及
        :type protocol_port: int
        """
        
        

        self._id = None
        self._address = None
        self._protocol_port = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if address is not None:
            self.address = address
        if protocol_port is not None:
            self.protocol_port = protocol_port

    @property
    def id(self):
        r"""Gets the id of this BatchDeleteMembersOption.

        **参数解释**： 需要删除的后端服务器ID。获取方式请参见[查询后端服务器列表](ListMembers.xml)或[后端服务器全局列表](ListAllMembers.xml)。  **约束限制**： - 若传入id则不能传其他参数，否则报错。  **取值范围**： 不涉及  **默认取值**： 不涉及  > 此处并非ECS服务器的ID，而是ELB为绑定的后端服务器自动生成的member ID。

        :return: The id of this BatchDeleteMembersOption.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this BatchDeleteMembersOption.

        **参数解释**： 需要删除的后端服务器ID。获取方式请参见[查询后端服务器列表](ListMembers.xml)或[后端服务器全局列表](ListAllMembers.xml)。  **约束限制**： - 若传入id则不能传其他参数，否则报错。  **取值范围**： 不涉及  **默认取值**： 不涉及  > 此处并非ECS服务器的ID，而是ELB为绑定的后端服务器自动生成的member ID。

        :param id: The id of this BatchDeleteMembersOption.
        :type id: str
        """
        self._id = id

    @property
    def address(self):
        r"""Gets the address of this BatchDeleteMembersOption.

        **参数解释**： 后端服务器IP地址。  **约束限制**： - address和protocol_port必须同时传入。 - 不能同时传入ID字段。  **取值范围**： 不涉及  **默认取值**： 不涉及

        :return: The address of this BatchDeleteMembersOption.
        :rtype: str
        """
        return self._address

    @address.setter
    def address(self, address):
        r"""Sets the address of this BatchDeleteMembersOption.

        **参数解释**： 后端服务器IP地址。  **约束限制**： - address和protocol_port必须同时传入。 - 不能同时传入ID字段。  **取值范围**： 不涉及  **默认取值**： 不涉及

        :param address: The address of this BatchDeleteMembersOption.
        :type address: str
        """
        self._address = address

    @property
    def protocol_port(self):
        r"""Gets the protocol_port of this BatchDeleteMembersOption.

        **参数解释**： 后端服务器端口。  **约束限制**： - address和protocol_port必须同时传入。 - 不能同时传入ID字段。 - 可以传0，用于删除端口透传pool下的member。  **取值范围**： 不涉及  **默认取值**： 不涉及

        :return: The protocol_port of this BatchDeleteMembersOption.
        :rtype: int
        """
        return self._protocol_port

    @protocol_port.setter
    def protocol_port(self, protocol_port):
        r"""Sets the protocol_port of this BatchDeleteMembersOption.

        **参数解释**： 后端服务器端口。  **约束限制**： - address和protocol_port必须同时传入。 - 不能同时传入ID字段。 - 可以传0，用于删除端口透传pool下的member。  **取值范围**： 不涉及  **默认取值**： 不涉及

        :param protocol_port: The protocol_port of this BatchDeleteMembersOption.
        :type protocol_port: int
        """
        self._protocol_port = protocol_port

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
        if not isinstance(other, BatchDeleteMembersOption):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
