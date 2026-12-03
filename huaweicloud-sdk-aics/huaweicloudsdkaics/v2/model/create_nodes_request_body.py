# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateNodesRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []
    sensitive_list.append('admin_password')

    openapi_types = {
        'count': 'int',
        'min_count': 'int',
        'node_type': 'str',
        'image_id': 'str',
        'keypair_name': 'str',
        'admin_password': 'str',
        'name': 'str',
        'cluster_id': 'str',
        'network_interfaces': 'list[NodeNetworkInterfaceOption]',
        'root_volume': 'NodeRootVolume',
        'data_volume': 'list[NodeDataVolume]',
        'market_options': 'NodeMarketOptions',
        'user_data': 'str',
        'tags': 'list[TagKv]',
        'metadata': 'list[Metadata]'
    }

    attribute_map = {
        'count': 'count',
        'min_count': 'min_count',
        'node_type': 'node_type',
        'image_id': 'image_id',
        'keypair_name': 'keypair_name',
        'admin_password': 'admin_password',
        'name': 'name',
        'cluster_id': 'cluster_id',
        'network_interfaces': 'network_interfaces',
        'root_volume': 'root_volume',
        'data_volume': 'data_volume',
        'market_options': 'market_options',
        'user_data': 'user_data',
        'tags': 'tags',
        'metadata': 'metadata'
    }

    def __init__(self, count=None, min_count=None, node_type=None, image_id=None, keypair_name=None, admin_password=None, name=None, cluster_id=None, network_interfaces=None, root_volume=None, data_volume=None, market_options=None, user_data=None, tags=None, metadata=None):
        r"""CreateNodesRequestBody

        The model defined in huaweicloud sdk

        :param count: **参数解释**: 创建节点的数量。 **约束限制**: 单次最多创建50个。 **取值范围**: 1-50。 **默认取值**: 不涉及。 
        :type count: int
        :param min_count: **参数解释**: 要求最少成功的节点数量。当成功数量少于该值时，HPS会回退所有已创建的资源。 **约束限制**: 不能超过count的值。 **取值范围**: 1-count。 **默认取值**: 1。 
        :type min_count: int
        :param node_type: **参数解释**: 节点规格。 **约束限制**: 需要该规格保证可售卖。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。可通过查询节点规格列表获取。 **默认取值**: 不涉及。 
        :type node_type: str
        :param image_id: **参数解释**: 节点镜像ID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，可通过镜像服务控制台获取。 **默认取值**: 不涉及。 
        :type image_id: str
        :param keypair_name: **参数解释**: 节点登录密钥对名称。 **约束限制**: 与admin_password互斥，不能同时设置；如需使用私有镜像的默认密码，则两者都不设置。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。可通过密钥对管理控制台获取。 **默认取值**: 不涉及。 
        :type keypair_name: str
        :param admin_password: **参数解释**: 节点登录密码。 **约束限制**: 与keypair_name互斥，不能同时设置；如需使用私有镜像的默认密码，则两者都不设置。 admin_password存在时，不能设置user_data。 密码复杂度要求：8-26位，至少包含大写字母、小写字母、数字和特殊字符中的三种。 不能包含用户名或倒序的用户名（root）。 **取值范围**: 长度为8-26。 **默认取值**: 不涉及。 
        :type admin_password: str
        :param name: **参数解释**: 节点名称。批量创建时系统自动添加序号后缀。 **约束限制**: 同一租户下名称不可重复。 **取值范围**: 长度1-58（预留6字符给批量序号后缀），只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 **默认取值**: 不涉及。 
        :type name: str
        :param cluster_id: **参数解释**: 集群唯一标识UUID。创建的节点将归属于该集群。 **约束限制**: 不涉及。 **取值范围**: UUID格式。可通过查询集群列表接口获取。 **默认取值**: 不涉及。 
        :type cluster_id: str
        :param network_interfaces: **参数解释**: 子网网卡信息，主网卡为数组索引为0的子网。 **约束限制**: 创建时网卡数量上限为3个。所有网卡需归属同一个VPC。 **取值范围**: 网卡数量为1-3。 **默认取值**: 不涉及。 
        :type network_interfaces: list[:class:`huaweicloudsdkaics.v2.NodeNetworkInterfaceOption`]
        :param root_volume: 
        :type root_volume: :class:`huaweicloudsdkaics.v2.NodeRootVolume`
        :param data_volume: **参数解释**: 数据盘信息。 **约束限制**: 创建时数据盘数量上限为8个。 **取值范围**: 数据盘数量为0-8。 **默认取值**: 不涉及。 
        :type data_volume: list[:class:`huaweicloudsdkaics.v2.NodeDataVolume`]
        :param market_options: 
        :type market_options: :class:`huaweicloudsdkaics.v2.NodeMarketOptions`
        :param user_data: **参数解释**: 节点初始化配置数据。注入的数据为需要base64编码后的内容。 **约束限制**: 必须base64转码，转码后长度不大于40k。 **取值范围**: 长度为0-40960。 **默认取值**: 不涉及。 
        :type user_data: str
        :param tags: **参数解释**: 租户标签。 **约束限制**: 不涉及。 **取值范围**: 标签数量为0-20。 **默认取值**: 不涉及。 
        :type tags: list[:class:`huaweicloudsdkaics.v2.TagKv`]
        :param metadata: **参数解释**: 节点元数据。 **约束限制**: 不允许传入重复key、黑名单中的key或以_sys_开头的key。 **取值范围**: 元数据数量为0-5。 **默认取值**: 不涉及。 
        :type metadata: list[:class:`huaweicloudsdkaics.v2.Metadata`]
        """
        
        

        self._count = None
        self._min_count = None
        self._node_type = None
        self._image_id = None
        self._keypair_name = None
        self._admin_password = None
        self._name = None
        self._cluster_id = None
        self._network_interfaces = None
        self._root_volume = None
        self._data_volume = None
        self._market_options = None
        self._user_data = None
        self._tags = None
        self._metadata = None
        self.discriminator = None

        self.count = count
        if min_count is not None:
            self.min_count = min_count
        self.node_type = node_type
        self.image_id = image_id
        if keypair_name is not None:
            self.keypair_name = keypair_name
        if admin_password is not None:
            self.admin_password = admin_password
        self.name = name
        self.cluster_id = cluster_id
        self.network_interfaces = network_interfaces
        self.root_volume = root_volume
        if data_volume is not None:
            self.data_volume = data_volume
        self.market_options = market_options
        if user_data is not None:
            self.user_data = user_data
        if tags is not None:
            self.tags = tags
        if metadata is not None:
            self.metadata = metadata

    @property
    def count(self):
        r"""Gets the count of this CreateNodesRequestBody.

        **参数解释**: 创建节点的数量。 **约束限制**: 单次最多创建50个。 **取值范围**: 1-50。 **默认取值**: 不涉及。 

        :return: The count of this CreateNodesRequestBody.
        :rtype: int
        """
        return self._count

    @count.setter
    def count(self, count):
        r"""Sets the count of this CreateNodesRequestBody.

        **参数解释**: 创建节点的数量。 **约束限制**: 单次最多创建50个。 **取值范围**: 1-50。 **默认取值**: 不涉及。 

        :param count: The count of this CreateNodesRequestBody.
        :type count: int
        """
        self._count = count

    @property
    def min_count(self):
        r"""Gets the min_count of this CreateNodesRequestBody.

        **参数解释**: 要求最少成功的节点数量。当成功数量少于该值时，HPS会回退所有已创建的资源。 **约束限制**: 不能超过count的值。 **取值范围**: 1-count。 **默认取值**: 1。 

        :return: The min_count of this CreateNodesRequestBody.
        :rtype: int
        """
        return self._min_count

    @min_count.setter
    def min_count(self, min_count):
        r"""Sets the min_count of this CreateNodesRequestBody.

        **参数解释**: 要求最少成功的节点数量。当成功数量少于该值时，HPS会回退所有已创建的资源。 **约束限制**: 不能超过count的值。 **取值范围**: 1-count。 **默认取值**: 1。 

        :param min_count: The min_count of this CreateNodesRequestBody.
        :type min_count: int
        """
        self._min_count = min_count

    @property
    def node_type(self):
        r"""Gets the node_type of this CreateNodesRequestBody.

        **参数解释**: 节点规格。 **约束限制**: 需要该规格保证可售卖。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。可通过查询节点规格列表获取。 **默认取值**: 不涉及。 

        :return: The node_type of this CreateNodesRequestBody.
        :rtype: str
        """
        return self._node_type

    @node_type.setter
    def node_type(self, node_type):
        r"""Sets the node_type of this CreateNodesRequestBody.

        **参数解释**: 节点规格。 **约束限制**: 需要该规格保证可售卖。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。可通过查询节点规格列表获取。 **默认取值**: 不涉及。 

        :param node_type: The node_type of this CreateNodesRequestBody.
        :type node_type: str
        """
        self._node_type = node_type

    @property
    def image_id(self):
        r"""Gets the image_id of this CreateNodesRequestBody.

        **参数解释**: 节点镜像ID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，可通过镜像服务控制台获取。 **默认取值**: 不涉及。 

        :return: The image_id of this CreateNodesRequestBody.
        :rtype: str
        """
        return self._image_id

    @image_id.setter
    def image_id(self, image_id):
        r"""Sets the image_id of this CreateNodesRequestBody.

        **参数解释**: 节点镜像ID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，可通过镜像服务控制台获取。 **默认取值**: 不涉及。 

        :param image_id: The image_id of this CreateNodesRequestBody.
        :type image_id: str
        """
        self._image_id = image_id

    @property
    def keypair_name(self):
        r"""Gets the keypair_name of this CreateNodesRequestBody.

        **参数解释**: 节点登录密钥对名称。 **约束限制**: 与admin_password互斥，不能同时设置；如需使用私有镜像的默认密码，则两者都不设置。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。可通过密钥对管理控制台获取。 **默认取值**: 不涉及。 

        :return: The keypair_name of this CreateNodesRequestBody.
        :rtype: str
        """
        return self._keypair_name

    @keypair_name.setter
    def keypair_name(self, keypair_name):
        r"""Sets the keypair_name of this CreateNodesRequestBody.

        **参数解释**: 节点登录密钥对名称。 **约束限制**: 与admin_password互斥，不能同时设置；如需使用私有镜像的默认密码，则两者都不设置。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。可通过密钥对管理控制台获取。 **默认取值**: 不涉及。 

        :param keypair_name: The keypair_name of this CreateNodesRequestBody.
        :type keypair_name: str
        """
        self._keypair_name = keypair_name

    @property
    def admin_password(self):
        r"""Gets the admin_password of this CreateNodesRequestBody.

        **参数解释**: 节点登录密码。 **约束限制**: 与keypair_name互斥，不能同时设置；如需使用私有镜像的默认密码，则两者都不设置。 admin_password存在时，不能设置user_data。 密码复杂度要求：8-26位，至少包含大写字母、小写字母、数字和特殊字符中的三种。 不能包含用户名或倒序的用户名（root）。 **取值范围**: 长度为8-26。 **默认取值**: 不涉及。 

        :return: The admin_password of this CreateNodesRequestBody.
        :rtype: str
        """
        return self._admin_password

    @admin_password.setter
    def admin_password(self, admin_password):
        r"""Sets the admin_password of this CreateNodesRequestBody.

        **参数解释**: 节点登录密码。 **约束限制**: 与keypair_name互斥，不能同时设置；如需使用私有镜像的默认密码，则两者都不设置。 admin_password存在时，不能设置user_data。 密码复杂度要求：8-26位，至少包含大写字母、小写字母、数字和特殊字符中的三种。 不能包含用户名或倒序的用户名（root）。 **取值范围**: 长度为8-26。 **默认取值**: 不涉及。 

        :param admin_password: The admin_password of this CreateNodesRequestBody.
        :type admin_password: str
        """
        self._admin_password = admin_password

    @property
    def name(self):
        r"""Gets the name of this CreateNodesRequestBody.

        **参数解释**: 节点名称。批量创建时系统自动添加序号后缀。 **约束限制**: 同一租户下名称不可重复。 **取值范围**: 长度1-58（预留6字符给批量序号后缀），只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :return: The name of this CreateNodesRequestBody.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this CreateNodesRequestBody.

        **参数解释**: 节点名称。批量创建时系统自动添加序号后缀。 **约束限制**: 同一租户下名称不可重复。 **取值范围**: 长度1-58（预留6字符给批量序号后缀），只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :param name: The name of this CreateNodesRequestBody.
        :type name: str
        """
        self._name = name

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this CreateNodesRequestBody.

        **参数解释**: 集群唯一标识UUID。创建的节点将归属于该集群。 **约束限制**: 不涉及。 **取值范围**: UUID格式。可通过查询集群列表接口获取。 **默认取值**: 不涉及。 

        :return: The cluster_id of this CreateNodesRequestBody.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this CreateNodesRequestBody.

        **参数解释**: 集群唯一标识UUID。创建的节点将归属于该集群。 **约束限制**: 不涉及。 **取值范围**: UUID格式。可通过查询集群列表接口获取。 **默认取值**: 不涉及。 

        :param cluster_id: The cluster_id of this CreateNodesRequestBody.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def network_interfaces(self):
        r"""Gets the network_interfaces of this CreateNodesRequestBody.

        **参数解释**: 子网网卡信息，主网卡为数组索引为0的子网。 **约束限制**: 创建时网卡数量上限为3个。所有网卡需归属同一个VPC。 **取值范围**: 网卡数量为1-3。 **默认取值**: 不涉及。 

        :return: The network_interfaces of this CreateNodesRequestBody.
        :rtype: list[:class:`huaweicloudsdkaics.v2.NodeNetworkInterfaceOption`]
        """
        return self._network_interfaces

    @network_interfaces.setter
    def network_interfaces(self, network_interfaces):
        r"""Sets the network_interfaces of this CreateNodesRequestBody.

        **参数解释**: 子网网卡信息，主网卡为数组索引为0的子网。 **约束限制**: 创建时网卡数量上限为3个。所有网卡需归属同一个VPC。 **取值范围**: 网卡数量为1-3。 **默认取值**: 不涉及。 

        :param network_interfaces: The network_interfaces of this CreateNodesRequestBody.
        :type network_interfaces: list[:class:`huaweicloudsdkaics.v2.NodeNetworkInterfaceOption`]
        """
        self._network_interfaces = network_interfaces

    @property
    def root_volume(self):
        r"""Gets the root_volume of this CreateNodesRequestBody.

        :return: The root_volume of this CreateNodesRequestBody.
        :rtype: :class:`huaweicloudsdkaics.v2.NodeRootVolume`
        """
        return self._root_volume

    @root_volume.setter
    def root_volume(self, root_volume):
        r"""Sets the root_volume of this CreateNodesRequestBody.

        :param root_volume: The root_volume of this CreateNodesRequestBody.
        :type root_volume: :class:`huaweicloudsdkaics.v2.NodeRootVolume`
        """
        self._root_volume = root_volume

    @property
    def data_volume(self):
        r"""Gets the data_volume of this CreateNodesRequestBody.

        **参数解释**: 数据盘信息。 **约束限制**: 创建时数据盘数量上限为8个。 **取值范围**: 数据盘数量为0-8。 **默认取值**: 不涉及。 

        :return: The data_volume of this CreateNodesRequestBody.
        :rtype: list[:class:`huaweicloudsdkaics.v2.NodeDataVolume`]
        """
        return self._data_volume

    @data_volume.setter
    def data_volume(self, data_volume):
        r"""Sets the data_volume of this CreateNodesRequestBody.

        **参数解释**: 数据盘信息。 **约束限制**: 创建时数据盘数量上限为8个。 **取值范围**: 数据盘数量为0-8。 **默认取值**: 不涉及。 

        :param data_volume: The data_volume of this CreateNodesRequestBody.
        :type data_volume: list[:class:`huaweicloudsdkaics.v2.NodeDataVolume`]
        """
        self._data_volume = data_volume

    @property
    def market_options(self):
        r"""Gets the market_options of this CreateNodesRequestBody.

        :return: The market_options of this CreateNodesRequestBody.
        :rtype: :class:`huaweicloudsdkaics.v2.NodeMarketOptions`
        """
        return self._market_options

    @market_options.setter
    def market_options(self, market_options):
        r"""Sets the market_options of this CreateNodesRequestBody.

        :param market_options: The market_options of this CreateNodesRequestBody.
        :type market_options: :class:`huaweicloudsdkaics.v2.NodeMarketOptions`
        """
        self._market_options = market_options

    @property
    def user_data(self):
        r"""Gets the user_data of this CreateNodesRequestBody.

        **参数解释**: 节点初始化配置数据。注入的数据为需要base64编码后的内容。 **约束限制**: 必须base64转码，转码后长度不大于40k。 **取值范围**: 长度为0-40960。 **默认取值**: 不涉及。 

        :return: The user_data of this CreateNodesRequestBody.
        :rtype: str
        """
        return self._user_data

    @user_data.setter
    def user_data(self, user_data):
        r"""Sets the user_data of this CreateNodesRequestBody.

        **参数解释**: 节点初始化配置数据。注入的数据为需要base64编码后的内容。 **约束限制**: 必须base64转码，转码后长度不大于40k。 **取值范围**: 长度为0-40960。 **默认取值**: 不涉及。 

        :param user_data: The user_data of this CreateNodesRequestBody.
        :type user_data: str
        """
        self._user_data = user_data

    @property
    def tags(self):
        r"""Gets the tags of this CreateNodesRequestBody.

        **参数解释**: 租户标签。 **约束限制**: 不涉及。 **取值范围**: 标签数量为0-20。 **默认取值**: 不涉及。 

        :return: The tags of this CreateNodesRequestBody.
        :rtype: list[:class:`huaweicloudsdkaics.v2.TagKv`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this CreateNodesRequestBody.

        **参数解释**: 租户标签。 **约束限制**: 不涉及。 **取值范围**: 标签数量为0-20。 **默认取值**: 不涉及。 

        :param tags: The tags of this CreateNodesRequestBody.
        :type tags: list[:class:`huaweicloudsdkaics.v2.TagKv`]
        """
        self._tags = tags

    @property
    def metadata(self):
        r"""Gets the metadata of this CreateNodesRequestBody.

        **参数解释**: 节点元数据。 **约束限制**: 不允许传入重复key、黑名单中的key或以_sys_开头的key。 **取值范围**: 元数据数量为0-5。 **默认取值**: 不涉及。 

        :return: The metadata of this CreateNodesRequestBody.
        :rtype: list[:class:`huaweicloudsdkaics.v2.Metadata`]
        """
        return self._metadata

    @metadata.setter
    def metadata(self, metadata):
        r"""Sets the metadata of this CreateNodesRequestBody.

        **参数解释**: 节点元数据。 **约束限制**: 不允许传入重复key、黑名单中的key或以_sys_开头的key。 **取值范围**: 元数据数量为0-5。 **默认取值**: 不涉及。 

        :param metadata: The metadata of this CreateNodesRequestBody.
        :type metadata: list[:class:`huaweicloudsdkaics.v2.Metadata`]
        """
        self._metadata = metadata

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
        if not isinstance(other, CreateNodesRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
