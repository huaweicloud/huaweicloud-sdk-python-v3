# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchReimageRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'hypernode_ids': 'list[str]',
        'node_ids': 'list[str]',
        'image_id': 'str',
        'user_data': 'str',
        'auto_start': 'bool',
        'keypair_name': 'str'
    }

    attribute_map = {
        'hypernode_ids': 'hypernode_ids',
        'node_ids': 'node_ids',
        'image_id': 'image_id',
        'user_data': 'user_data',
        'auto_start': 'auto_start',
        'keypair_name': 'keypair_name'
    }

    def __init__(self, hypernode_ids=None, node_ids=None, image_id=None, user_data=None, auto_start=None, keypair_name=None):
        r"""BatchReimageRequestBody

        The model defined in huaweicloud sdk

        :param hypernode_ids: **参数解释** : 超节点ID列表。 **约束限制** : 与node_ids互斥，最多3个超节点ID。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 
        :type hypernode_ids: list[str]
        :param node_ids: **参数解释** : 节点ID列表。 **约束限制** : 单次最多128个，与hypernode_ids互斥。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 
        :type node_ids: list[str]
        :param image_id: **参数解释** : 镜像ID。 **约束限制** : 不涉及 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值** : 不涉及。 
        :type image_id: str
        :param user_data: **参数解释** : 用户数据，需要对原始信息进行Base64编码。 **约束限制** : 长度1~40960。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 
        :type user_data: str
        :param auto_start: **参数解释** : 是否自动启动。 **约束限制** : 不涉及。 **取值范围** :  - true - false  **默认取值** : 不涉及。 
        :type auto_start: bool
        :param keypair_name: **参数解释** : 密钥对名称。 **约束限制** : 长度1~128。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 
        :type keypair_name: str
        """
        
        

        self._hypernode_ids = None
        self._node_ids = None
        self._image_id = None
        self._user_data = None
        self._auto_start = None
        self._keypair_name = None
        self.discriminator = None

        if hypernode_ids is not None:
            self.hypernode_ids = hypernode_ids
        if node_ids is not None:
            self.node_ids = node_ids
        self.image_id = image_id
        if user_data is not None:
            self.user_data = user_data
        if auto_start is not None:
            self.auto_start = auto_start
        if keypair_name is not None:
            self.keypair_name = keypair_name

    @property
    def hypernode_ids(self):
        r"""Gets the hypernode_ids of this BatchReimageRequestBody.

        **参数解释** : 超节点ID列表。 **约束限制** : 与node_ids互斥，最多3个超节点ID。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 

        :return: The hypernode_ids of this BatchReimageRequestBody.
        :rtype: list[str]
        """
        return self._hypernode_ids

    @hypernode_ids.setter
    def hypernode_ids(self, hypernode_ids):
        r"""Sets the hypernode_ids of this BatchReimageRequestBody.

        **参数解释** : 超节点ID列表。 **约束限制** : 与node_ids互斥，最多3个超节点ID。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 

        :param hypernode_ids: The hypernode_ids of this BatchReimageRequestBody.
        :type hypernode_ids: list[str]
        """
        self._hypernode_ids = hypernode_ids

    @property
    def node_ids(self):
        r"""Gets the node_ids of this BatchReimageRequestBody.

        **参数解释** : 节点ID列表。 **约束限制** : 单次最多128个，与hypernode_ids互斥。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 

        :return: The node_ids of this BatchReimageRequestBody.
        :rtype: list[str]
        """
        return self._node_ids

    @node_ids.setter
    def node_ids(self, node_ids):
        r"""Sets the node_ids of this BatchReimageRequestBody.

        **参数解释** : 节点ID列表。 **约束限制** : 单次最多128个，与hypernode_ids互斥。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 

        :param node_ids: The node_ids of this BatchReimageRequestBody.
        :type node_ids: list[str]
        """
        self._node_ids = node_ids

    @property
    def image_id(self):
        r"""Gets the image_id of this BatchReimageRequestBody.

        **参数解释** : 镜像ID。 **约束限制** : 不涉及 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值** : 不涉及。 

        :return: The image_id of this BatchReimageRequestBody.
        :rtype: str
        """
        return self._image_id

    @image_id.setter
    def image_id(self, image_id):
        r"""Sets the image_id of this BatchReimageRequestBody.

        **参数解释** : 镜像ID。 **约束限制** : 不涉及 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值** : 不涉及。 

        :param image_id: The image_id of this BatchReimageRequestBody.
        :type image_id: str
        """
        self._image_id = image_id

    @property
    def user_data(self):
        r"""Gets the user_data of this BatchReimageRequestBody.

        **参数解释** : 用户数据，需要对原始信息进行Base64编码。 **约束限制** : 长度1~40960。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 

        :return: The user_data of this BatchReimageRequestBody.
        :rtype: str
        """
        return self._user_data

    @user_data.setter
    def user_data(self, user_data):
        r"""Sets the user_data of this BatchReimageRequestBody.

        **参数解释** : 用户数据，需要对原始信息进行Base64编码。 **约束限制** : 长度1~40960。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 

        :param user_data: The user_data of this BatchReimageRequestBody.
        :type user_data: str
        """
        self._user_data = user_data

    @property
    def auto_start(self):
        r"""Gets the auto_start of this BatchReimageRequestBody.

        **参数解释** : 是否自动启动。 **约束限制** : 不涉及。 **取值范围** :  - true - false  **默认取值** : 不涉及。 

        :return: The auto_start of this BatchReimageRequestBody.
        :rtype: bool
        """
        return self._auto_start

    @auto_start.setter
    def auto_start(self, auto_start):
        r"""Sets the auto_start of this BatchReimageRequestBody.

        **参数解释** : 是否自动启动。 **约束限制** : 不涉及。 **取值范围** :  - true - false  **默认取值** : 不涉及。 

        :param auto_start: The auto_start of this BatchReimageRequestBody.
        :type auto_start: bool
        """
        self._auto_start = auto_start

    @property
    def keypair_name(self):
        r"""Gets the keypair_name of this BatchReimageRequestBody.

        **参数解释** : 密钥对名称。 **约束限制** : 长度1~128。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 

        :return: The keypair_name of this BatchReimageRequestBody.
        :rtype: str
        """
        return self._keypair_name

    @keypair_name.setter
    def keypair_name(self, keypair_name):
        r"""Sets the keypair_name of this BatchReimageRequestBody.

        **参数解释** : 密钥对名称。 **约束限制** : 长度1~128。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 

        :param keypair_name: The keypair_name of this BatchReimageRequestBody.
        :type keypair_name: str
        """
        self._keypair_name = keypair_name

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
        if not isinstance(other, BatchReimageRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
