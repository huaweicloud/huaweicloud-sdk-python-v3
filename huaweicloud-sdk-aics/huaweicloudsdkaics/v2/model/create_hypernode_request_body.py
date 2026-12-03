# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateHypernodeRequestBody:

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
        'hypernode_type': 'str',
        'image_id': 'str',
        'keypair_name': 'str',
        'admin_password': 'str',
        'name': 'str',
        'node_name_prefix': 'str',
        'cluster_id': 'str',
        'hyper_group_id': 'str',
        'hyper_group_create_strategy': 'str',
        'network_interfaces': 'list[HypernodeNetworkInterface]',
        'root_volume': 'HypernodeRootVolume',
        'data_volume': 'list[HypernodeDataVolume]',
        'market_options': 'HypernodeMarketOptions',
        'user_data': 'str',
        'tags': 'list[TagKv]',
        'sync_tags_to_nodes': 'bool',
        'metadata': 'list[Metadata]'
    }

    attribute_map = {
        'count': 'count',
        'hypernode_type': 'hypernode_type',
        'image_id': 'image_id',
        'keypair_name': 'keypair_name',
        'admin_password': 'admin_password',
        'name': 'name',
        'node_name_prefix': 'node_name_prefix',
        'cluster_id': 'cluster_id',
        'hyper_group_id': 'hyper_group_id',
        'hyper_group_create_strategy': 'hyper_group_create_strategy',
        'network_interfaces': 'network_interfaces',
        'root_volume': 'root_volume',
        'data_volume': 'data_volume',
        'market_options': 'market_options',
        'user_data': 'user_data',
        'tags': 'tags',
        'sync_tags_to_nodes': 'sync_tags_to_nodes',
        'metadata': 'metadata'
    }

    def __init__(self, count=None, hypernode_type=None, image_id=None, keypair_name=None, admin_password=None, name=None, node_name_prefix=None, cluster_id=None, hyper_group_id=None, hyper_group_create_strategy=None, network_interfaces=None, root_volume=None, data_volume=None, market_options=None, user_data=None, tags=None, sync_tags_to_nodes=None, metadata=None):
        r"""CreateHypernodeRequestBody

        The model defined in huaweicloud sdk

        :param count: **参数解释**: 批量创建超节点的数量。 **约束限制**: 最多10台。 **取值范围**: 1~10。 **默认取值**: 1。 
        :type count: int
        :param hypernode_type: **参数解释**: 超节点规格。 **约束限制**: 需要该产品规格保证可售卖。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。可通过查询超节点规格列表获取。 **默认取值**: 不涉及。 
        :type hypernode_type: str
        :param image_id: **参数解释**: 超节点镜像ID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，可通过镜像服务控制台获取。 **默认取值**: 不涉及。 
        :type image_id: str
        :param keypair_name: **参数解释**: 超节点登录密钥对名称。 **约束限制**: 与admin_password互斥，不能同时设置；如需使用私有镜像的默认密码，则两者都不设置。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。可通过密钥对管理控制台获取。 **默认取值**: 不涉及。 
        :type keypair_name: str
        :param admin_password: **参数解释**: 超节点登录密码。 **约束限制**: 与keypair_name互斥，不能同时设置；如需使用私有镜像的默认密码，则两者都不设置。 admin_password存在时，不能设置user_data。 密码复杂度要求：8-26位，至少包含大写字母、小写字母、数字和特殊字符中的三种。 不能包含用户名或倒序的用户名（root）。 **取值范围**: 长度为8-26。 **默认取值**: 不涉及。 
        :type admin_password: str
        :param name: **参数解释**: 超节点名称。批量创建时，后缀自增，形式：name-01，name-02。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 **默认取值**: 不涉及。 
        :type name: str
        :param node_name_prefix: **参数解释**: 节点名称前缀。 **约束限制**: 不涉及。 **取值范围**: 只能由英文字母、数字、下划线、点组成，且长度不超过56。 **默认取值**: 不涉及。 
        :type node_name_prefix: str
        :param cluster_id: **参数解释**: 集群唯一标识UUID。 **约束限制**: cluster_id与hyper_group_id二选一，必须填写其中一个。若两个都填写，则校验hyper_group_id是否属于该cluster_id。 **取值范围**: UUID格式。可通过查询集群列表接口获取，或从集群管理控制台获取。 **默认取值**: 不涉及。 
        :type cluster_id: str
        :param hyper_group_id: **参数解释**: 超节点组唯一标识UUID。 **约束限制**: cluster_id与hyper_group_id二选一，必须填写其中一个。若两个都填写，则校验hyper_group_id是否属于该cluster_id。 **取值范围**: UUID格式。可通过查询超节点组列表接口获取。 **默认取值**: 不涉及。 
        :type hyper_group_id: str
        :param hyper_group_create_strategy: **参数解释**: 批量创建超节点时组的创建策略。 **约束限制**: 与hyper_group_id互斥，不能同时指定。若hyper_group_id和本参数均未指定，则默认使用HYPERNODES_IN_ONE_GROUP。 **取值范围**:  - HYPERNODES_IN_ONE_GROUP: 所有超节点创建在同一个组中。 - ONE_GROUP_PER_HYPERNODE: 每个超节点单独创建一个独立的组。  **默认取值**: HYPERNODES_IN_ONE_GROUP。 
        :type hyper_group_create_strategy: str
        :param network_interfaces: **参数解释**: 子网网卡信息，主网卡为数组索引为0的子网。 **约束限制**: 创建时网卡数量上限为3个，后续可以按需添加网卡，直到产品规格的最大网卡数量上限。 **取值范围**: 网卡数量为1-3。 **默认取值**: 不涉及。 
        :type network_interfaces: list[:class:`huaweicloudsdkaics.v2.HypernodeNetworkInterface`]
        :param root_volume: 
        :type root_volume: :class:`huaweicloudsdkaics.v2.HypernodeRootVolume`
        :param data_volume: **参数解释**: 数据盘信息。 **约束限制**: 创建时数据盘数量上限为8个，后续可以按需添加数据盘，直到产品规格的最大磁盘数量上限。 **取值范围**: 数据盘数量为0-8。 **默认取值**: 不涉及。 
        :type data_volume: list[:class:`huaweicloudsdkaics.v2.HypernodeDataVolume`]
        :param market_options: 
        :type market_options: :class:`huaweicloudsdkaics.v2.HypernodeMarketOptions`
        :param user_data: **参数解释**: 云服务器初始化配置数据。注入的数据为需要base64编码后的内容。 **约束限制**: 必须base64转码，转码后长度不大于40k。 **取值范围**: 长度为0-40960。 **默认取值**: 不涉及。 
        :type user_data: str
        :param tags: **参数解释**: 租户标签。 **约束限制**: 不涉及。 **取值范围**: 标签数量为0-20。 **默认取值**: 不涉及。 
        :type tags: list[:class:`huaweicloudsdkaics.v2.TagKv`]
        :param sync_tags_to_nodes: **参数解释**: 是否将标签同步到子节点。 **约束限制**: 不涉及。 **取值范围**: true：同步标签到子节点。 false：不同步标签到子节点。 **默认取值**: false。 
        :type sync_tags_to_nodes: bool
        :param metadata: **参数解释**: 超节点元数据。 **约束限制**: 不允许传入重复key、黑名单中的key或以_sys_开头的key。 **取值范围**: 元数据数量为0-5。 **默认取值**: 不涉及。 
        :type metadata: list[:class:`huaweicloudsdkaics.v2.Metadata`]
        """
        
        

        self._count = None
        self._hypernode_type = None
        self._image_id = None
        self._keypair_name = None
        self._admin_password = None
        self._name = None
        self._node_name_prefix = None
        self._cluster_id = None
        self._hyper_group_id = None
        self._hyper_group_create_strategy = None
        self._network_interfaces = None
        self._root_volume = None
        self._data_volume = None
        self._market_options = None
        self._user_data = None
        self._tags = None
        self._sync_tags_to_nodes = None
        self._metadata = None
        self.discriminator = None

        if count is not None:
            self.count = count
        self.hypernode_type = hypernode_type
        self.image_id = image_id
        if keypair_name is not None:
            self.keypair_name = keypair_name
        if admin_password is not None:
            self.admin_password = admin_password
        self.name = name
        if node_name_prefix is not None:
            self.node_name_prefix = node_name_prefix
        if cluster_id is not None:
            self.cluster_id = cluster_id
        if hyper_group_id is not None:
            self.hyper_group_id = hyper_group_id
        if hyper_group_create_strategy is not None:
            self.hyper_group_create_strategy = hyper_group_create_strategy
        self.network_interfaces = network_interfaces
        self.root_volume = root_volume
        if data_volume is not None:
            self.data_volume = data_volume
        self.market_options = market_options
        if user_data is not None:
            self.user_data = user_data
        if tags is not None:
            self.tags = tags
        if sync_tags_to_nodes is not None:
            self.sync_tags_to_nodes = sync_tags_to_nodes
        if metadata is not None:
            self.metadata = metadata

    @property
    def count(self):
        r"""Gets the count of this CreateHypernodeRequestBody.

        **参数解释**: 批量创建超节点的数量。 **约束限制**: 最多10台。 **取值范围**: 1~10。 **默认取值**: 1。 

        :return: The count of this CreateHypernodeRequestBody.
        :rtype: int
        """
        return self._count

    @count.setter
    def count(self, count):
        r"""Sets the count of this CreateHypernodeRequestBody.

        **参数解释**: 批量创建超节点的数量。 **约束限制**: 最多10台。 **取值范围**: 1~10。 **默认取值**: 1。 

        :param count: The count of this CreateHypernodeRequestBody.
        :type count: int
        """
        self._count = count

    @property
    def hypernode_type(self):
        r"""Gets the hypernode_type of this CreateHypernodeRequestBody.

        **参数解释**: 超节点规格。 **约束限制**: 需要该产品规格保证可售卖。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。可通过查询超节点规格列表获取。 **默认取值**: 不涉及。 

        :return: The hypernode_type of this CreateHypernodeRequestBody.
        :rtype: str
        """
        return self._hypernode_type

    @hypernode_type.setter
    def hypernode_type(self, hypernode_type):
        r"""Sets the hypernode_type of this CreateHypernodeRequestBody.

        **参数解释**: 超节点规格。 **约束限制**: 需要该产品规格保证可售卖。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。可通过查询超节点规格列表获取。 **默认取值**: 不涉及。 

        :param hypernode_type: The hypernode_type of this CreateHypernodeRequestBody.
        :type hypernode_type: str
        """
        self._hypernode_type = hypernode_type

    @property
    def image_id(self):
        r"""Gets the image_id of this CreateHypernodeRequestBody.

        **参数解释**: 超节点镜像ID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，可通过镜像服务控制台获取。 **默认取值**: 不涉及。 

        :return: The image_id of this CreateHypernodeRequestBody.
        :rtype: str
        """
        return self._image_id

    @image_id.setter
    def image_id(self, image_id):
        r"""Sets the image_id of this CreateHypernodeRequestBody.

        **参数解释**: 超节点镜像ID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，可通过镜像服务控制台获取。 **默认取值**: 不涉及。 

        :param image_id: The image_id of this CreateHypernodeRequestBody.
        :type image_id: str
        """
        self._image_id = image_id

    @property
    def keypair_name(self):
        r"""Gets the keypair_name of this CreateHypernodeRequestBody.

        **参数解释**: 超节点登录密钥对名称。 **约束限制**: 与admin_password互斥，不能同时设置；如需使用私有镜像的默认密码，则两者都不设置。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。可通过密钥对管理控制台获取。 **默认取值**: 不涉及。 

        :return: The keypair_name of this CreateHypernodeRequestBody.
        :rtype: str
        """
        return self._keypair_name

    @keypair_name.setter
    def keypair_name(self, keypair_name):
        r"""Sets the keypair_name of this CreateHypernodeRequestBody.

        **参数解释**: 超节点登录密钥对名称。 **约束限制**: 与admin_password互斥，不能同时设置；如需使用私有镜像的默认密码，则两者都不设置。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。可通过密钥对管理控制台获取。 **默认取值**: 不涉及。 

        :param keypair_name: The keypair_name of this CreateHypernodeRequestBody.
        :type keypair_name: str
        """
        self._keypair_name = keypair_name

    @property
    def admin_password(self):
        r"""Gets the admin_password of this CreateHypernodeRequestBody.

        **参数解释**: 超节点登录密码。 **约束限制**: 与keypair_name互斥，不能同时设置；如需使用私有镜像的默认密码，则两者都不设置。 admin_password存在时，不能设置user_data。 密码复杂度要求：8-26位，至少包含大写字母、小写字母、数字和特殊字符中的三种。 不能包含用户名或倒序的用户名（root）。 **取值范围**: 长度为8-26。 **默认取值**: 不涉及。 

        :return: The admin_password of this CreateHypernodeRequestBody.
        :rtype: str
        """
        return self._admin_password

    @admin_password.setter
    def admin_password(self, admin_password):
        r"""Sets the admin_password of this CreateHypernodeRequestBody.

        **参数解释**: 超节点登录密码。 **约束限制**: 与keypair_name互斥，不能同时设置；如需使用私有镜像的默认密码，则两者都不设置。 admin_password存在时，不能设置user_data。 密码复杂度要求：8-26位，至少包含大写字母、小写字母、数字和特殊字符中的三种。 不能包含用户名或倒序的用户名（root）。 **取值范围**: 长度为8-26。 **默认取值**: 不涉及。 

        :param admin_password: The admin_password of this CreateHypernodeRequestBody.
        :type admin_password: str
        """
        self._admin_password = admin_password

    @property
    def name(self):
        r"""Gets the name of this CreateHypernodeRequestBody.

        **参数解释**: 超节点名称。批量创建时，后缀自增，形式：name-01，name-02。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :return: The name of this CreateHypernodeRequestBody.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this CreateHypernodeRequestBody.

        **参数解释**: 超节点名称。批量创建时，后缀自增，形式：name-01，name-02。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :param name: The name of this CreateHypernodeRequestBody.
        :type name: str
        """
        self._name = name

    @property
    def node_name_prefix(self):
        r"""Gets the node_name_prefix of this CreateHypernodeRequestBody.

        **参数解释**: 节点名称前缀。 **约束限制**: 不涉及。 **取值范围**: 只能由英文字母、数字、下划线、点组成，且长度不超过56。 **默认取值**: 不涉及。 

        :return: The node_name_prefix of this CreateHypernodeRequestBody.
        :rtype: str
        """
        return self._node_name_prefix

    @node_name_prefix.setter
    def node_name_prefix(self, node_name_prefix):
        r"""Sets the node_name_prefix of this CreateHypernodeRequestBody.

        **参数解释**: 节点名称前缀。 **约束限制**: 不涉及。 **取值范围**: 只能由英文字母、数字、下划线、点组成，且长度不超过56。 **默认取值**: 不涉及。 

        :param node_name_prefix: The node_name_prefix of this CreateHypernodeRequestBody.
        :type node_name_prefix: str
        """
        self._node_name_prefix = node_name_prefix

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this CreateHypernodeRequestBody.

        **参数解释**: 集群唯一标识UUID。 **约束限制**: cluster_id与hyper_group_id二选一，必须填写其中一个。若两个都填写，则校验hyper_group_id是否属于该cluster_id。 **取值范围**: UUID格式。可通过查询集群列表接口获取，或从集群管理控制台获取。 **默认取值**: 不涉及。 

        :return: The cluster_id of this CreateHypernodeRequestBody.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this CreateHypernodeRequestBody.

        **参数解释**: 集群唯一标识UUID。 **约束限制**: cluster_id与hyper_group_id二选一，必须填写其中一个。若两个都填写，则校验hyper_group_id是否属于该cluster_id。 **取值范围**: UUID格式。可通过查询集群列表接口获取，或从集群管理控制台获取。 **默认取值**: 不涉及。 

        :param cluster_id: The cluster_id of this CreateHypernodeRequestBody.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def hyper_group_id(self):
        r"""Gets the hyper_group_id of this CreateHypernodeRequestBody.

        **参数解释**: 超节点组唯一标识UUID。 **约束限制**: cluster_id与hyper_group_id二选一，必须填写其中一个。若两个都填写，则校验hyper_group_id是否属于该cluster_id。 **取值范围**: UUID格式。可通过查询超节点组列表接口获取。 **默认取值**: 不涉及。 

        :return: The hyper_group_id of this CreateHypernodeRequestBody.
        :rtype: str
        """
        return self._hyper_group_id

    @hyper_group_id.setter
    def hyper_group_id(self, hyper_group_id):
        r"""Sets the hyper_group_id of this CreateHypernodeRequestBody.

        **参数解释**: 超节点组唯一标识UUID。 **约束限制**: cluster_id与hyper_group_id二选一，必须填写其中一个。若两个都填写，则校验hyper_group_id是否属于该cluster_id。 **取值范围**: UUID格式。可通过查询超节点组列表接口获取。 **默认取值**: 不涉及。 

        :param hyper_group_id: The hyper_group_id of this CreateHypernodeRequestBody.
        :type hyper_group_id: str
        """
        self._hyper_group_id = hyper_group_id

    @property
    def hyper_group_create_strategy(self):
        r"""Gets the hyper_group_create_strategy of this CreateHypernodeRequestBody.

        **参数解释**: 批量创建超节点时组的创建策略。 **约束限制**: 与hyper_group_id互斥，不能同时指定。若hyper_group_id和本参数均未指定，则默认使用HYPERNODES_IN_ONE_GROUP。 **取值范围**:  - HYPERNODES_IN_ONE_GROUP: 所有超节点创建在同一个组中。 - ONE_GROUP_PER_HYPERNODE: 每个超节点单独创建一个独立的组。  **默认取值**: HYPERNODES_IN_ONE_GROUP。 

        :return: The hyper_group_create_strategy of this CreateHypernodeRequestBody.
        :rtype: str
        """
        return self._hyper_group_create_strategy

    @hyper_group_create_strategy.setter
    def hyper_group_create_strategy(self, hyper_group_create_strategy):
        r"""Sets the hyper_group_create_strategy of this CreateHypernodeRequestBody.

        **参数解释**: 批量创建超节点时组的创建策略。 **约束限制**: 与hyper_group_id互斥，不能同时指定。若hyper_group_id和本参数均未指定，则默认使用HYPERNODES_IN_ONE_GROUP。 **取值范围**:  - HYPERNODES_IN_ONE_GROUP: 所有超节点创建在同一个组中。 - ONE_GROUP_PER_HYPERNODE: 每个超节点单独创建一个独立的组。  **默认取值**: HYPERNODES_IN_ONE_GROUP。 

        :param hyper_group_create_strategy: The hyper_group_create_strategy of this CreateHypernodeRequestBody.
        :type hyper_group_create_strategy: str
        """
        self._hyper_group_create_strategy = hyper_group_create_strategy

    @property
    def network_interfaces(self):
        r"""Gets the network_interfaces of this CreateHypernodeRequestBody.

        **参数解释**: 子网网卡信息，主网卡为数组索引为0的子网。 **约束限制**: 创建时网卡数量上限为3个，后续可以按需添加网卡，直到产品规格的最大网卡数量上限。 **取值范围**: 网卡数量为1-3。 **默认取值**: 不涉及。 

        :return: The network_interfaces of this CreateHypernodeRequestBody.
        :rtype: list[:class:`huaweicloudsdkaics.v2.HypernodeNetworkInterface`]
        """
        return self._network_interfaces

    @network_interfaces.setter
    def network_interfaces(self, network_interfaces):
        r"""Sets the network_interfaces of this CreateHypernodeRequestBody.

        **参数解释**: 子网网卡信息，主网卡为数组索引为0的子网。 **约束限制**: 创建时网卡数量上限为3个，后续可以按需添加网卡，直到产品规格的最大网卡数量上限。 **取值范围**: 网卡数量为1-3。 **默认取值**: 不涉及。 

        :param network_interfaces: The network_interfaces of this CreateHypernodeRequestBody.
        :type network_interfaces: list[:class:`huaweicloudsdkaics.v2.HypernodeNetworkInterface`]
        """
        self._network_interfaces = network_interfaces

    @property
    def root_volume(self):
        r"""Gets the root_volume of this CreateHypernodeRequestBody.

        :return: The root_volume of this CreateHypernodeRequestBody.
        :rtype: :class:`huaweicloudsdkaics.v2.HypernodeRootVolume`
        """
        return self._root_volume

    @root_volume.setter
    def root_volume(self, root_volume):
        r"""Sets the root_volume of this CreateHypernodeRequestBody.

        :param root_volume: The root_volume of this CreateHypernodeRequestBody.
        :type root_volume: :class:`huaweicloudsdkaics.v2.HypernodeRootVolume`
        """
        self._root_volume = root_volume

    @property
    def data_volume(self):
        r"""Gets the data_volume of this CreateHypernodeRequestBody.

        **参数解释**: 数据盘信息。 **约束限制**: 创建时数据盘数量上限为8个，后续可以按需添加数据盘，直到产品规格的最大磁盘数量上限。 **取值范围**: 数据盘数量为0-8。 **默认取值**: 不涉及。 

        :return: The data_volume of this CreateHypernodeRequestBody.
        :rtype: list[:class:`huaweicloudsdkaics.v2.HypernodeDataVolume`]
        """
        return self._data_volume

    @data_volume.setter
    def data_volume(self, data_volume):
        r"""Sets the data_volume of this CreateHypernodeRequestBody.

        **参数解释**: 数据盘信息。 **约束限制**: 创建时数据盘数量上限为8个，后续可以按需添加数据盘，直到产品规格的最大磁盘数量上限。 **取值范围**: 数据盘数量为0-8。 **默认取值**: 不涉及。 

        :param data_volume: The data_volume of this CreateHypernodeRequestBody.
        :type data_volume: list[:class:`huaweicloudsdkaics.v2.HypernodeDataVolume`]
        """
        self._data_volume = data_volume

    @property
    def market_options(self):
        r"""Gets the market_options of this CreateHypernodeRequestBody.

        :return: The market_options of this CreateHypernodeRequestBody.
        :rtype: :class:`huaweicloudsdkaics.v2.HypernodeMarketOptions`
        """
        return self._market_options

    @market_options.setter
    def market_options(self, market_options):
        r"""Sets the market_options of this CreateHypernodeRequestBody.

        :param market_options: The market_options of this CreateHypernodeRequestBody.
        :type market_options: :class:`huaweicloudsdkaics.v2.HypernodeMarketOptions`
        """
        self._market_options = market_options

    @property
    def user_data(self):
        r"""Gets the user_data of this CreateHypernodeRequestBody.

        **参数解释**: 云服务器初始化配置数据。注入的数据为需要base64编码后的内容。 **约束限制**: 必须base64转码，转码后长度不大于40k。 **取值范围**: 长度为0-40960。 **默认取值**: 不涉及。 

        :return: The user_data of this CreateHypernodeRequestBody.
        :rtype: str
        """
        return self._user_data

    @user_data.setter
    def user_data(self, user_data):
        r"""Sets the user_data of this CreateHypernodeRequestBody.

        **参数解释**: 云服务器初始化配置数据。注入的数据为需要base64编码后的内容。 **约束限制**: 必须base64转码，转码后长度不大于40k。 **取值范围**: 长度为0-40960。 **默认取值**: 不涉及。 

        :param user_data: The user_data of this CreateHypernodeRequestBody.
        :type user_data: str
        """
        self._user_data = user_data

    @property
    def tags(self):
        r"""Gets the tags of this CreateHypernodeRequestBody.

        **参数解释**: 租户标签。 **约束限制**: 不涉及。 **取值范围**: 标签数量为0-20。 **默认取值**: 不涉及。 

        :return: The tags of this CreateHypernodeRequestBody.
        :rtype: list[:class:`huaweicloudsdkaics.v2.TagKv`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this CreateHypernodeRequestBody.

        **参数解释**: 租户标签。 **约束限制**: 不涉及。 **取值范围**: 标签数量为0-20。 **默认取值**: 不涉及。 

        :param tags: The tags of this CreateHypernodeRequestBody.
        :type tags: list[:class:`huaweicloudsdkaics.v2.TagKv`]
        """
        self._tags = tags

    @property
    def sync_tags_to_nodes(self):
        r"""Gets the sync_tags_to_nodes of this CreateHypernodeRequestBody.

        **参数解释**: 是否将标签同步到子节点。 **约束限制**: 不涉及。 **取值范围**: true：同步标签到子节点。 false：不同步标签到子节点。 **默认取值**: false。 

        :return: The sync_tags_to_nodes of this CreateHypernodeRequestBody.
        :rtype: bool
        """
        return self._sync_tags_to_nodes

    @sync_tags_to_nodes.setter
    def sync_tags_to_nodes(self, sync_tags_to_nodes):
        r"""Sets the sync_tags_to_nodes of this CreateHypernodeRequestBody.

        **参数解释**: 是否将标签同步到子节点。 **约束限制**: 不涉及。 **取值范围**: true：同步标签到子节点。 false：不同步标签到子节点。 **默认取值**: false。 

        :param sync_tags_to_nodes: The sync_tags_to_nodes of this CreateHypernodeRequestBody.
        :type sync_tags_to_nodes: bool
        """
        self._sync_tags_to_nodes = sync_tags_to_nodes

    @property
    def metadata(self):
        r"""Gets the metadata of this CreateHypernodeRequestBody.

        **参数解释**: 超节点元数据。 **约束限制**: 不允许传入重复key、黑名单中的key或以_sys_开头的key。 **取值范围**: 元数据数量为0-5。 **默认取值**: 不涉及。 

        :return: The metadata of this CreateHypernodeRequestBody.
        :rtype: list[:class:`huaweicloudsdkaics.v2.Metadata`]
        """
        return self._metadata

    @metadata.setter
    def metadata(self, metadata):
        r"""Sets the metadata of this CreateHypernodeRequestBody.

        **参数解释**: 超节点元数据。 **约束限制**: 不允许传入重复key、黑名单中的key或以_sys_开头的key。 **取值范围**: 元数据数量为0-5。 **默认取值**: 不涉及。 

        :param metadata: The metadata of this CreateHypernodeRequestBody.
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
        if not isinstance(other, CreateHypernodeRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
