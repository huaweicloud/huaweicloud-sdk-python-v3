# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ScheduledEventNodeInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'node_id': 'str',
        'execute_options': 'ScheduledEventNodeInfoExecuteOptions'
    }

    attribute_map = {
        'node_id': 'node_id',
        'execute_options': 'execute_options'
    }

    def __init__(self, node_id=None, execute_options=None):
        r"""ScheduledEventNodeInfo

        The model defined in huaweicloud sdk

        :param node_id: **参数解释**: 节点ID，可以从查询节点列表接口的响应中获取。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type node_id: str
        :param execute_options: 
        :type execute_options: :class:`huaweicloudsdkaics.v2.ScheduledEventNodeInfoExecuteOptions`
        """
        
        

        self._node_id = None
        self._execute_options = None
        self.discriminator = None

        self.node_id = node_id
        if execute_options is not None:
            self.execute_options = execute_options

    @property
    def node_id(self):
        r"""Gets the node_id of this ScheduledEventNodeInfo.

        **参数解释**: 节点ID，可以从查询节点列表接口的响应中获取。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The node_id of this ScheduledEventNodeInfo.
        :rtype: str
        """
        return self._node_id

    @node_id.setter
    def node_id(self, node_id):
        r"""Sets the node_id of this ScheduledEventNodeInfo.

        **参数解释**: 节点ID，可以从查询节点列表接口的响应中获取。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param node_id: The node_id of this ScheduledEventNodeInfo.
        :type node_id: str
        """
        self._node_id = node_id

    @property
    def execute_options(self):
        r"""Gets the execute_options of this ScheduledEventNodeInfo.

        :return: The execute_options of this ScheduledEventNodeInfo.
        :rtype: :class:`huaweicloudsdkaics.v2.ScheduledEventNodeInfoExecuteOptions`
        """
        return self._execute_options

    @execute_options.setter
    def execute_options(self, execute_options):
        r"""Sets the execute_options of this ScheduledEventNodeInfo.

        :param execute_options: The execute_options of this ScheduledEventNodeInfo.
        :type execute_options: :class:`huaweicloudsdkaics.v2.ScheduledEventNodeInfoExecuteOptions`
        """
        self._execute_options = execute_options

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
        if not isinstance(other, ScheduledEventNodeInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
